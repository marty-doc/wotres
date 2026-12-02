# gui.battle_results.components.progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.battle_results.components.progress
- **Objects:** 350
- **Updated:** 2026-12-02 11:04:29

## Objects

### gui.battle_results.components.progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/components/progress.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 73, 
  "attribute_names": [
    "BATTLE_RESULTS", 
    "BattlePassConsts", 
    "BattlePassProgressBlock", 
    "BattlePassTextBonusesPacker", 
    "DogTagsProgressBlock", 
    "EVENT_TYPE", 
    "IBattlePassController", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "MIN_BATTLES_TO_SHOW_PROGRESS", 
    "MISSIONS_STATES", 
    "PMComplete", 
    "PROGRESS_ACTION", 
    "PrestigeProgress", 
    "PrestigeProgressVO", 
    "ProgressiveCustomizationVO", 
    "ProgressiveRewardVO", 
    "QUESTS_ALIASES", 
    "QuestProgressiveCustomizationVO", 
    "QuestsBonusComposer", 
    "QuestsProgressBlock", 
    "R", 
    "TOOLTIPS", 
    "Tankman", 
    "VehicleProgressBlock", 
    "VehicleProgressHelper", 
    "_POST_BATTLE_RES", 
    "_logger", 
    "_makeTankmanDescription", 
    "_makeTankmanVO", 
    "_makeUnlockModuleVO", 
    "_makeUnlockVehicleVO", 
    "_makeVehicleDescription", 
    "_ms", 
    "backport", 
    "base", 
    "battleMattersProgressFilter", 
    "chain", 
    "deepcopy", 
    "dependency", 
    "dogTagComposer", 
    "formatters", 
    "get2dProgressionStylePostBattleInfo", 
    "getC11n2dProgressionLinkBtnParams", 
    "getC11nProgressionLinkBtnParams", 
    "getDataByC11nQuest", 
    "getDogTagsProgress", 
    "getEventPostBattleInfo", 
    "getItemUnlockPricesVO", 
    "getLevelIconPath", 
    "getPrestigeProgress", 
    "getProgressiveCustomizationProgress", 
    "getProgressiveRewardVO", 
    "isC11nQuest", 
    "isPostProgressionChapter", 
    "isQuestCompleted", 
    "localizedFullName", 
    "logging", 
    "namedtuple", 
    "operator", 
    "packQuestProgressData", 
    "parseEventID", 
    "pm", 
    "prConst", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.BATTLE_RESULTS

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.BATTLE_RESULTS.getDetailsCalculation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.BATTLE_RESULTS.getDetailsTimeLbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.BATTLE_RESULTS.getTeamStatsInfotipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.BATTLE_RESULTS.getTeamStatsInfotipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.BATTLE_RESULTS.getTeamStatsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.BATTLE_RESULTS.getVehicleDeadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, intType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.BATTLE_RESULTS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.BattlePassConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "FAKE_QUEST_ID", 
    "FREE_MASK", 
    "MINIMAL_CHAPTER_NUMBER", 
    "PAID_MASK", 
    "RARE_REWARD_TAG", 
    "REWARD_BOTH", 
    "REWARD_FREE", 
    "REWARD_PAID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.BattlePassProgressBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_BattlePassProgressBlock__battlePass", 
    "_BattlePassProgressBlock__formatBattlePassPoints", 
    "_BattlePassProgressBlock__formatBattlePassProgress", 
    "_BattlePassProgressBlock__getChapterName", 
    "_BattlePassProgressBlock__getMissionState", 
    "_BattlePassProgressBlock__getPointsInfo", 
    "_BattlePassProgressBlock__getProgressBarType", 
    "_BattlePassProgressBlock__makePointsInfo", 
    "_BattlePassProgressBlock__makePointsList", 
    "_BattlePassProgressBlock__makeProgressAwards", 
    "_BattlePassProgressBlock__makeProgressList", 
    "_BattlePassProgressBlock__makeProgressQuestInfo", 
    "_getDescription", 
    "_getProgressDiffTooltip", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.BattlePassTextBonusesPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusFormatter", 
    "format"
  ], 
  "bases": [
    "gui.server_events.awards_formatters.AwardsPacker"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.BattlePassTextBonusesPacker._getBonusFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.BattlePassTextBonusesPacker"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.BattlePassTextBonusesPacker.format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.BattlePassTextBonusesPacker"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.DogTagsProgressBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_DogTagsProgressBlock__getInfoDescription", 
    "_DogTagsProgressBlock__getInfoTitle", 
    "_formatDogTag", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.DogTagsProgressBlock._DogTagsProgressBlock__getInfoDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dogTagProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.DogTagsProgressBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.DogTagsProgressBlock._DogTagsProgressBlock__getInfoTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (dogTagProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.DogTagsProgressBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.DogTagsProgressBlock._formatDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, dogTagProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.DogTagsProgressBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.DogTagsProgressBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.DogTagsProgressBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IBattlePassController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.progress.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components

### gui.battle_results.components.progress.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.progress.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.progress.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.battle_results.components.progress.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Vehicle Customization, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components

### gui.battle_results.components.progress.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components

### gui.battle_results.components.progress.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.progress.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Store and Purchases

### gui.battle_results.components.progress.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Sound and Audio, Battle Logic, Equipment and Consumables

### gui.battle_results.components.progress.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IBattlePassController"
}

**Additional Topics:** Entities and Components, Battle Logic, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.IEventsCache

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

### gui.battle_results.components.progress.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Entities and Components, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IEventsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.IItemsCache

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

### gui.battle_results.components.progress.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.IItemsCache"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.ILobbyContext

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

### gui.battle_results.components.progress.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.battle_results.components.progress.MIN_BATTLES_TO_SHOW_PROGRESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.MISSIONS_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPLETED", 
    "DISABLED", 
    "EVENT_STATUS", 
    "FULL_COMPLETED", 
    "IN_PROGRESS", 
    "IS_ON_PAUSE", 
    "NONE", 
    "NOT_AVAILABLE", 
    "WRONG_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.PMComplete

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PMComplete(isMainComplete, isAddComplete)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "isAddComplete", 
    "isMainComplete"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PMComplete._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.PMComplete"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PMComplete._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PMComplete object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.PMComplete"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PMComplete._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PMComplete object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.PMComplete"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PMComplete.isAddComplete

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PMComplete"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PMComplete.isMainComplete

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PMComplete"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PROGRESS_ACTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "NEW_FREE_SKILL_UNLOCK_TYPE", 
    "NEW_SKILL_UNLOCK_TYPE", 
    "PURCHASE_UNLOCK_TYPE", 
    "RESEARCH_UNLOCK_TYPE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PrestigeProgress(vehCD, oldGradeType, currentGradeType, oldGrade, currentGrade, oldLvl, newLvl, currentXP, currentNextLvlXP, oldXP, oldNextLvlXP, gainedXP)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "currentGrade", 
    "currentGradeType", 
    "currentNextLvlXP", 
    "currentXP", 
    "gainedXP", 
    "newLvl", 
    "oldGrade", 
    "oldGradeType", 
    "oldLvl", 
    "oldNextLvlXP", 
    "oldXP", 
    "vehCD"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PrestigeProgress object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PrestigeProgress object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress.currentGrade

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress.currentGradeType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress.currentNextLvlXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress.currentXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress.gainedXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress.newLvl

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress.oldGrade

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress.oldGradeType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress.oldLvl

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress.oldNextLvlXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress.oldXP

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgress.vehCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.progress.PrestigeProgress"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgressVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PrestigeProgressVO__createPrestigeVO", 
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgressVO._PrestigeProgressVO__createPrestigeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (prestigeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.PrestigeProgressVO"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.PrestigeProgressVO._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.PrestigeProgressVO"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.ProgressiveCustomizationVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_itemsCache", 
    "getVO"
  ], 
  "bases": [
    "gui.battle_results.components.base.DirectStatsItem"
  ]
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.ProgressiveCustomizationVO.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ProgressiveCustomizationVO"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.ProgressiveRewardVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_convert", 
    "eventsCache", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.ProgressiveRewardVO._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.ProgressiveRewardVO"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.QUESTS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "BATTLE_MATTERS_VIEW_LINKAGE", 
    "BATTLE_MATTERS_VIEW_PY_ALIAS", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_LINKAGE", 
    "CURRENT_VEHICLE_MISSIONS_VIEW_PY_ALIAS", 
    "EMPTY", 
    "FALLOUT_TILE_CHAINS_VIEW_ALIAS", 
    "FIRST_RUN", 
    "FREE_SLOTS_AND_FREE_QUESTS", 
    "LIVE_OPS_WEB_EVENTS_VIEW_LINKAGE", 
    "LIVE_OPS_WEB_EVENTS_VIEW_PY_ALIAS", 
    "MAPBOX_VIEW_LINKAGE", 
    "MAPBOX_VIEW_PY_ALIAS", 
    "MISSIONS_CATEGORIES_VIEW_LINKAGE", 
    "MISSIONS_CATEGORIES_VIEW_PY_ALIAS", 
    "MISSIONS_EVENT_BOARDS_BODY_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_CARD_RENDERER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_HEADER_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_LINKAGE", 
    "MISSIONS_EVENT_BOARDS_VIEW_PY_ALIAS", 
    "MISSIONS_FILTER_POPOVER_ALIAS", 
    "MISSIONS_GOLD_HEADER_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_LINKAGE", 
    "MISSIONS_GROUPED_VIEW_PY_ALIAS", 
    "MISSIONS_MARATHON_VIEW_LINKAGE", 
    "MISSIONS_MARATHON_VIEW_PY_ALIAS", 
    "MISSIONS_PREMIUM_BODY_LINKAGE", 
    "MISSIONS_PREMIUM_HEADER_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_LINKAGE", 
    "MISSIONS_PREMIUM_VIEW_PY_ALIAS", 
    "MISSIONS_TOKEN_POPOVER_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_ALIAS", 
    "MISSIONS_VEHICLE_SELECTOR_LINKAGE", 
    "MISSIONS_VIEW_PY_ALIASES", 
    "MISSION_CARD_RENDERER_LINKAGE", 
    "MISSION_PACK_CATEGORY_HEADER_LINKAGE", 
    "MISSION_PACK_CURRENT_VEHICLE_HEADER_LINKAGE", 
    "MISSION_PACK_MARATHON_BODY_LINKAGE", 
    "MISSION_PACK_MARATHON_HEADER_LINKAGE", 
    "NEED_RECEIVED_AWARD", 
    "RENDERER_TYPE_BLOCK_TITLE", 
    "RENDERER_TYPE_QUEST", 
    "SEASON_VIEW_TAB_FALLOUT", 
    "SEASON_VIEW_TAB_RANDOM", 
    "SLOTS_COUNT", 
    "VEHICLE_SELECTOR_CAROUSEL_ALIAS", 
    "VEHICLE_SELECTOR_CAROUSEL_LINKAGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.QuestProgressiveCustomizationVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_itemsCache", 
    "getVO"
  ], 
  "bases": [
    "gui.battle_results.components.base.DirectStatsItem"
  ]
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.QuestProgressiveCustomizationVO.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.QuestProgressiveCustomizationVO"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.QuestsBonusComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_packBonus", 
    "_packBonuses", 
    "addFormatter", 
    "getFormattedBonuses", 
    "getPreformattedBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.QuestsBonusComposer._packBonus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.QuestsBonusComposer"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.QuestsBonusComposer._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, preformattedBonuses, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.QuestsBonusComposer"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.QuestsBonusComposer.addFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.QuestsBonusComposer"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.QuestsBonusComposer.getFormattedBonuses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.QuestsBonusComposer"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.QuestsBonusComposer.getPreformattedBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.QuestsBonusComposer"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.QuestsProgressBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_QuestsProgressBlock__eventsCache", 
    "_QuestsProgressBlock__sortCommonQuestsFunc", 
    "_QuestsProgressBlock__sortPersonalMissions", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.QuestsProgressBlock._QuestsProgressBlock__sortCommonQuestsFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (aData, bData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.QuestsProgressBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.QuestsProgressBlock._QuestsProgressBlock__sortPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.QuestsProgressBlock"
}

**Additional Topics:** Missions and Objectives

### gui.battle_results.components.progress.QuestsProgressBlock.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.QuestsProgressBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.QuestsProgressBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.QuestsProgressBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.R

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

### gui.battle_results.components.progress.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Social Features and Communication

### gui.battle_results.components.progress.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.TOOLTIPS"
}

### gui.battle_results.components.progress.VehicleProgressBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_itemsCache", 
    "getVO", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.VehicleProgressBlock.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.VehicleProgressBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressBlock"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.VehicleProgressHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_VehicleProgressHelper__avgVehicleXp", 
    "_VehicleProgressHelper__getAvgBattles2NewSkill", 
    "_VehicleProgressHelper__getAvgBattles2Unlock", 
    "_VehicleProgressHelper__getBonusSkillsAmount", 
    "_VehicleProgressHelper__unlocks", 
    "_VehicleProgressHelper__vehTypeCompDescr", 
    "_VehicleProgressHelper__vehicle", 
    "_VehicleProgressHelper__vehicleXp", 
    "_getAvgVehicleXp", 
    "_itemsCache", 
    "_lobbyContext", 
    "clear", 
    "getNewSkilledTankmen", 
    "getReady2UnlockItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2NewSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avgTmanXp, tman)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2Unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockProps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.VehicleProgressHelper._VehicleProgressHelper__getBonusSkillsAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tmanToCheck, skillsCountBefore, skillsCountAfter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.VehicleProgressHelper._getAvgVehicleXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.VehicleProgressHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress.VehicleProgressHelper.getNewSkilledTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmenXps)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

**Additional Topics:** Vehicles, Battle Logic, Crew and Skills, Entities and Components

### gui.battle_results.components.progress.VehicleProgressHelper.getReady2UnlockItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleBattleXp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.VehicleProgressHelper"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress._POST_BATTLE_RES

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

### gui.battle_results.components.progress._logger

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### gui.battle_results.components.progress._makeTankmanDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (roleName, fullName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress._makeTankmanVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tman, newSkillEarned, bonusSkillsAmount, avgBattles2NewSkill, skinItem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress._makeUnlockModuleVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, unlockProps)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress._makeUnlockVehicleVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, unlockProps, avgBattlesTillUnlock)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### gui.battle_results.components.progress._makeVehicleDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.battleMattersProgressFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable, allCommonQuests)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.chain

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

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.chain"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.progress.chain"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.deepcopy

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.dogTagComposer

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.dog_tag_composer.DogTagComposerClient"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.get2dProgressionStylePostBattleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.getC11n2dProgressionLinkBtnParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.getC11nProgressionLinkBtnParams

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.getDataByC11nQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.getDogTagsProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.getEventPostBattleInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.battle_results.components.progress.getLevelIconPath

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehLevel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, File System and Packages

### gui.battle_results.components.progress.getPrestigeProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.getProgressiveCustomizationProgress

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (reusable)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.isC11nQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.isPostProgressionChapter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chapterID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.battle_results.components.progress.isQuestCompleted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (_, pPrev, pCur)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.localizedFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (crewSkin)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.battle_results.components.progress.packQuestProgressData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (qID, allCommonQuests, qProgress, isCompleted)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.battle_results.components.progress.parseEventID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

## Relationships

- gui.battle_results.components.progress.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.level (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.battle_results.components.progress.TOOLTIPS - **DECLARES_METHOD** -> gui.battle_results.components.progress.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isPaused (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getState (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isActive (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isBought (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.isVisible (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.battle_results.components.progress.IBattlePassController - **DECLARES_METHOD** -> gui.battle_results.components.progress.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.chain - **DECLARES_METHOD** -> gui.battle_results.components.progress.chain.from_iterable (Runtime class dictionary)
- gui.battle_results.components.progress.chain - **DECLARES_METHOD** -> gui.battle_results.components.progress.chain.next (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassTextBonusesPacker - **INHERITS** -> gui.server_events.awards_formatters.AwardsPacker (Runtime class __bases__)
- gui.battle_results.components.progress.BattlePassTextBonusesPacker - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassTextBonusesPacker._getBonusFormatter (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassTextBonusesPacker - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassTextBonusesPacker.format (Runtime class dictionary)
- gui.battle_results.components.progress.BATTLE_RESULTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.progress.BATTLE_RESULTS.getDetailsCalculation (Runtime class dictionary)
- gui.battle_results.components.progress.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.progress.BATTLE_RESULTS.getTeamStatsInfotipBody (Runtime class dictionary)
- gui.battle_results.components.progress.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.progress.BATTLE_RESULTS.getDetailsTimeLbl (Runtime class dictionary)
- gui.battle_results.components.progress.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.progress.BATTLE_RESULTS.getTeamStatsInfotipHeader (Runtime class dictionary)
- gui.battle_results.components.progress.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.progress.BATTLE_RESULTS.getTeamStatsLabel (Runtime class dictionary)
- gui.battle_results.components.progress.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.progress.BATTLE_RESULTS.getVehicleDeadState (Runtime class dictionary)
- gui.battle_results.components.progress - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_results.components.progress - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.battle_results.components.progress.DogTagsProgressBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.progress.DogTagsProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.DogTagsProgressBlock._DogTagsProgressBlock__getInfoDescription (Runtime class dictionary)
- gui.battle_results.components.progress.DogTagsProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.DogTagsProgressBlock._formatDogTag (Runtime class dictionary)
- gui.battle_results.components.progress.DogTagsProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.DogTagsProgressBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.progress.DogTagsProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.DogTagsProgressBlock._DogTagsProgressBlock__getInfoTitle (Runtime class dictionary)
- gui.battle_results.components.progress - **IMPORTS** -> gui.shared.gui_items.Tankman (Runtime module namespace reference)
- gui.battle_results.components.progress.QUESTS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.PrestigeProgress - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PrestigeProgress.currentGradeType (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PrestigeProgress.oldNextLvlXP (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_METHOD** -> gui.battle_results.components.progress.PrestigeProgress._make (Runtime class dictionary)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_METHOD** -> gui.battle_results.components.progress.PrestigeProgress._replace (Runtime class dictionary)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_METHOD** -> gui.battle_results.components.progress.PrestigeProgress._asdict (Runtime class dictionary)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PrestigeProgress.oldGrade (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PrestigeProgress.newLvl (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PrestigeProgress.oldLvl (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PrestigeProgress.gainedXP (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PrestigeProgress.currentNextLvlXP (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PrestigeProgress.oldXP (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PrestigeProgress.currentXP (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PrestigeProgress.vehCD (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PrestigeProgress.currentGrade (Runtime property descriptor)
- gui.battle_results.components.progress.PrestigeProgress - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PrestigeProgress.oldGradeType (Runtime property descriptor)
- gui.battle_results.components.progress.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getGroups (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.IEventsCache.prefetcher (Runtime property descriptor)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.fini (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.IEventsCache.questsProgress (Runtime property descriptor)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getCompensation (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.IEventsCache.isStarted (Runtime property descriptor)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.start (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.IEventsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.stop (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.init (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.clear (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getRentAction (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getEvents (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getActions (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.update (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getItemAction (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.battle_results.components.progress.IEventsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.battle_results.components.progress.QuestProgressiveCustomizationVO - **INHERITS** -> gui.battle_results.components.base.DirectStatsItem (Runtime class __bases__)
- gui.battle_results.components.progress.QuestProgressiveCustomizationVO - **DECLARES_METHOD** -> gui.battle_results.components.progress.QuestProgressiveCustomizationVO.getVO (Runtime class dictionary)
- gui.battle_results.components.progress - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_results.components.progress.QuestsProgressBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.progress.QuestsProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.QuestsProgressBlock._QuestsProgressBlock__sortPersonalMissions (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.QuestsProgressBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.QuestsProgressBlock._QuestsProgressBlock__sortCommonQuestsFunc (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.QuestsProgressBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.progress - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_results.components.progress - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_results.components.progress - **IMPORTS** -> personal_missions (Runtime module namespace reference)
- gui.battle_results.components.progress.PrestigeProgressVO - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.progress.PrestigeProgressVO - **DECLARES_METHOD** -> gui.battle_results.components.progress.PrestigeProgressVO._convert (Runtime class dictionary)
- gui.battle_results.components.progress.PrestigeProgressVO - **DECLARES_METHOD** -> gui.battle_results.components.progress.PrestigeProgressVO._PrestigeProgressVO__createPrestigeVO (Runtime class dictionary)
- gui.battle_results.components.progress.PMComplete - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.progress.PMComplete - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PMComplete.isMainComplete (Runtime property descriptor)
- gui.battle_results.components.progress.PMComplete - **DECLARES_METHOD** -> gui.battle_results.components.progress.PMComplete._replace (Runtime class dictionary)
- gui.battle_results.components.progress.PMComplete - **DECLARES_METHOD** -> gui.battle_results.components.progress.PMComplete._asdict (Runtime class dictionary)
- gui.battle_results.components.progress.PMComplete - **DECLARES_METHOD** -> gui.battle_results.components.progress.PMComplete._make (Runtime class dictionary)
- gui.battle_results.components.progress.PMComplete - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.PMComplete.isAddComplete (Runtime property descriptor)
- gui.battle_results.components.progress.MISSIONS_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.progress.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.battle_results.components.progress.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.IItemsCache.waitForSync (Runtime property descriptor)
- gui.battle_results.components.progress.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.IItemsCache.items (Runtime property descriptor)
- gui.battle_results.components.progress.IItemsCache - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.battle_results.components.progress.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IItemsCache.update (Runtime class dictionary)
- gui.battle_results.components.progress.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IItemsCache.fini (Runtime class dictionary)
- gui.battle_results.components.progress.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IItemsCache.init (Runtime class dictionary)
- gui.battle_results.components.progress.IItemsCache - **DECLARES_METHOD** -> gui.battle_results.components.progress.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.update (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.clear (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_PROPERTY** -> gui.battle_results.components.progress.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.battle_results.components.progress.ILobbyContext - **DECLARES_METHOD** -> gui.battle_results.components.progress.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.components.progress.VehicleProgressHelper.getNewSkilledTankmen (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.components.progress.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2Unlock (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.components.progress.VehicleProgressHelper._getAvgVehicleXp (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.components.progress.VehicleProgressHelper.clear (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.components.progress.VehicleProgressHelper.getReady2UnlockItems (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.components.progress.VehicleProgressHelper._VehicleProgressHelper__getAvgBattles2NewSkill (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressHelper - **DECLARES_METHOD** -> gui.battle_results.components.progress.VehicleProgressHelper._VehicleProgressHelper__getBonusSkillsAmount (Runtime class dictionary)
- gui.battle_results.components.progress - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_results.components.progress.QuestsBonusComposer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress.QuestsBonusComposer - **DECLARES_METHOD** -> gui.battle_results.components.progress.QuestsBonusComposer._packBonuses (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsBonusComposer - **DECLARES_METHOD** -> gui.battle_results.components.progress.QuestsBonusComposer.getFormattedBonuses (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsBonusComposer - **DECLARES_METHOD** -> gui.battle_results.components.progress.QuestsBonusComposer.addFormatter (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsBonusComposer - **DECLARES_METHOD** -> gui.battle_results.components.progress.QuestsBonusComposer.getPreformattedBonuses (Runtime class dictionary)
- gui.battle_results.components.progress.QuestsBonusComposer - **DECLARES_METHOD** -> gui.battle_results.components.progress.QuestsBonusComposer._packBonus (Runtime class dictionary)
- gui.battle_results.components.progress.ProgressiveCustomizationVO - **INHERITS** -> gui.battle_results.components.base.DirectStatsItem (Runtime class __bases__)
- gui.battle_results.components.progress.ProgressiveCustomizationVO - **DECLARES_METHOD** -> gui.battle_results.components.progress.ProgressiveCustomizationVO.getVO (Runtime class dictionary)
- gui.battle_results.components.progress.PROGRESS_ACTION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.progress - **IMPORTS** -> gui.server_events.formatters (Runtime module namespace reference)
- gui.battle_results.components.progress.VehicleProgressBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.progress.VehicleProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.VehicleProgressBlock.getVO (Runtime class dictionary)
- gui.battle_results.components.progress.VehicleProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.VehicleProgressBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.progress - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_results.components.progress - **EXPOSES_RUNTIME_INSTANCE** -> gui.dog_tag_composer.DogTagComposerClient (Instance found in module global namespace)
- gui.battle_results.components.progress.ProgressiveRewardVO - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.progress.ProgressiveRewardVO - **DECLARES_METHOD** -> gui.battle_results.components.progress.ProgressiveRewardVO._convert (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressList (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._getProgressDiffTooltip (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsInfo (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getProgressBarType (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getPointsInfo (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressAwards (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getMissionState (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._getDescription (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makeProgressQuestInfo (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassProgress (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__formatBattlePassPoints (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__makePointsList (Runtime class dictionary)
- gui.battle_results.components.progress.BattlePassProgressBlock - **DECLARES_METHOD** -> gui.battle_results.components.progress.BattlePassProgressBlock._BattlePassProgressBlock__getChapterName (Runtime class dictionary)
- gui.battle_results.components.progress.prConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)