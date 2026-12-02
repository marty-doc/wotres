# gui.battle_results.components.style

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/gui.battle_results.components.style
- **Objects:** 89
- **Updated:** 2026-12-02 11:04:30

## Objects

### gui.battle_results.components.style

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_results/components/style.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "BATTLE_RESULTS", 
    "EmptyStatRow", 
    "GroupMiddleLabelBlock", 
    "I18nDeathReason", 
    "IGR_TYPE", 
    "LINE_BRAKE_STR", 
    "MetersToKillometersItem", 
    "NORMAL_STAT_ROW", 
    "R", 
    "RedSlashedValuesBlock", 
    "SMALL_STAT_LINE", 
    "SlashedValuesBlock", 
    "StatRow", 
    "TwoItemsWithSlashBlock", 
    "WIDE_STAT_ROW", 
    "XpStatsItem", 
    "_DIFF_FORMAT", 
    "_LINE_FEED", 
    "_RedSlashedValueItem", 
    "_RedSlashedValuesMeta", 
    "_SPLASH_CHAR_EMPTY_STAT", 
    "_SPLASH_CHAR_NO_EMPTY_STAT", 
    "_STATS_INFOTIP_HEADER_FORMAT", 
    "_SlashedValueItem", 
    "_SlashedValuesMeta", 
    "_VEHICLE_STATE_PREFIX", 
    "_VEHICLE_STATE_SUFFIX", 
    "_makeModuleTooltipLabel", 
    "backport", 
    "base", 
    "getFractionalFormatIfNoEmpty", 
    "getIntegralFormatIfNoEmpty", 
    "getTooltipParamsStyle", 
    "getUnknownPlayerName", 
    "i18n", 
    "makeAOGASFactorValue", 
    "makeBadgeIcon", 
    "makeCreditsLabel", 
    "makeCriticalModuleTooltipLabel", 
    "makeCrystalLabel", 
    "makeDestroyedModuleTooltipLabel", 
    "makeFreeXpLabel", 
    "makeGoldLabel", 
    "makeHtmlString", 
    "makeI18nDeathReason", 
    "makeIGRBonusLabel", 
    "makeIGRBonusValue", 
    "makeIGRIcon", 
    "makeMarksOfMasteryText", 
    "makeMultiLineHtmlString", 
    "makeMultiXPFactorValue", 
    "makePercentLabel", 
    "makeRankedNickNameHugeValue", 
    "makeRankedNickNameValue", 
    "makeRankedPointHugeValue", 
    "makeRankedPointValue", 
    "makeRankedResultsTitle", 
    "makeStatRow", 
    "makeStatValue", 
    "makeTankmenTooltipLabel", 
    "makeTeamKillerText", 
    "makeTimeStatsVO", 
    "makeTooltip", 
    "makeXpLabel", 
    "markValueAsEmpty", 
    "markValueAsError", 
    "markVehicleAsTeamKiller", 
    "namedtuple", 
    "settings", 
    "text_styles"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.BATTLE_RESULTS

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

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.BATTLE_RESULTS.getDetailsCalculation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.BATTLE_RESULTS"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.BATTLE_RESULTS.getDetailsTimeLbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.BATTLE_RESULTS"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.BATTLE_RESULTS.getTeamStatsInfotipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.BATTLE_RESULTS"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.BATTLE_RESULTS.getTeamStatsInfotipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.BATTLE_RESULTS"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.BATTLE_RESULTS.getTeamStatsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, statName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.BATTLE_RESULTS"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.BATTLE_RESULTS.getVehicleDeadState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, intType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.BATTLE_RESULTS"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.EmptyStatRow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.style.StatRow"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.GroupMiddleLabelBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.base.DirectStatsItem"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.I18nDeathReason

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

I18nDeathReason(i18nString, prefix, suffix)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "i18nString", 
    "prefix", 
    "suffix"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.I18nDeathReason._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.I18nDeathReason"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.I18nDeathReason._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new I18nDeathReason object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.I18nDeathReason"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.I18nDeathReason._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new I18nDeathReason object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.I18nDeathReason"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.I18nDeathReason.i18nString

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.style.I18nDeathReason"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.I18nDeathReason.prefix

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.style.I18nDeathReason"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.I18nDeathReason.suffix

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_results.components.style.I18nDeathReason"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.IGR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "BASE", 
    "NONE", 
    "PREMIUM", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.LINE_BRAKE_STR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<br/>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.MetersToKillometersItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.MetersToKillometersItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.MetersToKillometersItem"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.NORMAL_STAT_ROW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

normalLine

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Vehicle Customization, Entities and Components

### gui.battle_results.components.style.RedSlashedValuesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.style.TwoItemsWithSlashBlock"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.SMALL_STAT_LINE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

smallLineUI

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.SlashedValuesBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.battle_results.components.style.TwoItemsWithSlashBlock"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.StatRow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "column1", 
    "column2", 
    "column3", 
    "column4", 
    "getVO", 
    "label", 
    "lineType", 
    "setRecord", 
    "text"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.StatRow.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.StatRow"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.StatRow.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, record, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.StatRow"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.TwoItemsWithSlashBlock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clone", 
    "setRecord"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsBlock"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.TwoItemsWithSlashBlock.clone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *exclude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.TwoItemsWithSlashBlock"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.TwoItemsWithSlashBlock.setRecord

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.TwoItemsWithSlashBlock"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.WIDE_STAT_ROW

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

wideLine

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.XpStatsItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.XpStatsItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style.XpStatsItem"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._DIFF_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

+ {}

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._LINE_FEED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**




**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._RedSlashedValueItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._RedSlashedValueItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style._RedSlashedValueItem"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._RedSlashedValuesMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "generateVO", 
    "registerComponent"
  ], 
  "bases": [
    "gui.battle_results.components.base.ListMeta"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._RedSlashedValuesMeta.generateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style._RedSlashedValuesMeta"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._RedSlashedValuesMeta.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style._RedSlashedValuesMeta"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._SPLASH_CHAR_NO_EMPTY_STAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._STATS_INFOTIP_HEADER_FORMAT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

#battle_results:team/stats/infotip_{0}/header

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._SlashedValueItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_convert"
  ], 
  "bases": [
    "gui.battle_results.components.base.StatsItem"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._SlashedValueItem._convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, reusable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style._SlashedValueItem"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._SlashedValuesMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "generateVO", 
    "registerComponent"
  ], 
  "bases": [
    "gui.battle_results.components.base.ListMeta"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._SlashedValuesMeta.generateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, components)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style._SlashedValuesMeta"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._SlashedValuesMeta.registerComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_results.components.style._SlashedValuesMeta"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._VEHICLE_STATE_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{0} (

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._VEHICLE_STATE_SUFFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style._makeModuleTooltipLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (module, suffix)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.getFractionalFormatIfNoEmpty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.getIntegralFormatIfNoEmpty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.getTooltipParamsStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramKey=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.getUnknownPlayerName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isEnemy=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeAOGASFactorValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeBadgeIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (badge)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeCreditsLabel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeCriticalModuleTooltipLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (module)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Damage and Destruction, Entities and Components

### gui.battle_results.components.style.makeCrystalLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeDestroyedModuleTooltipLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (module)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Damage and Destruction, Entities and Components

### gui.battle_results.components.style.makeFreeXpLabel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeGoldLabel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeI18nDeathReason

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (deathReason)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeIGRBonusLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (igrIcon)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeIGRBonusValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (factor)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeIGRIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (igrType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeMarksOfMasteryText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (marksOfMastery, totalVehicles)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeMultiLineHtmlString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seq)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeMultiXPFactorValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makePercentLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeRankedNickNameHugeValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.battle_results.components.style.makeRankedNickNameValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.battle_results.components.style.makeRankedPointHugeValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pointsValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.battle_results.components.style.makeRankedPointValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pointsValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.battle_results.components.style.makeRankedResultsTitle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (title)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Vehicle Customization, Entities and Components

### gui.battle_results.components.style.makeStatRow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (label=, labelArgs=, column1=, column2=, column3=, column4=, htmlKey=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeStatValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (field, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeTankmenTooltipLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeTeamKillerText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeTimeStatsVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (field, value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.makeXpLabel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.markValueAsEmpty

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.markValueAsError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.markVehicleAsTeamKiller

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

### gui.battle_results.components.style.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Entities and Components, Equipment and Consumables

## Relationships

- gui.battle_results.components.style.RedSlashedValuesBlock - **INHERITS** -> gui.battle_results.components.style.TwoItemsWithSlashBlock (Runtime class __bases__)
- gui.battle_results.components.style.BATTLE_RESULTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_results.components.style.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.style.BATTLE_RESULTS.getDetailsCalculation (Runtime class dictionary)
- gui.battle_results.components.style.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.style.BATTLE_RESULTS.getTeamStatsInfotipBody (Runtime class dictionary)
- gui.battle_results.components.style.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.style.BATTLE_RESULTS.getDetailsTimeLbl (Runtime class dictionary)
- gui.battle_results.components.style.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.style.BATTLE_RESULTS.getTeamStatsInfotipHeader (Runtime class dictionary)
- gui.battle_results.components.style.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.style.BATTLE_RESULTS.getTeamStatsLabel (Runtime class dictionary)
- gui.battle_results.components.style.BATTLE_RESULTS - **DECLARES_METHOD** -> gui.battle_results.components.style.BATTLE_RESULTS.getVehicleDeadState (Runtime class dictionary)
- gui.battle_results.components.style.StatRow - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.style.StatRow - **DECLARES_METHOD** -> gui.battle_results.components.style.StatRow.getVO (Runtime class dictionary)
- gui.battle_results.components.style.StatRow - **DECLARES_METHOD** -> gui.battle_results.components.style.StatRow.setRecord (Runtime class dictionary)
- gui.battle_results.components.style._RedSlashedValueItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.style._RedSlashedValueItem - **DECLARES_METHOD** -> gui.battle_results.components.style._RedSlashedValueItem._convert (Runtime class dictionary)
- gui.battle_results.components.style - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.battle_results.components.style.I18nDeathReason - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.battle_results.components.style.I18nDeathReason - **DECLARES_METHOD** -> gui.battle_results.components.style.I18nDeathReason._make (Runtime class dictionary)
- gui.battle_results.components.style.I18nDeathReason - **DECLARES_PROPERTY** -> gui.battle_results.components.style.I18nDeathReason.i18nString (Runtime property descriptor)
- gui.battle_results.components.style.I18nDeathReason - **DECLARES_METHOD** -> gui.battle_results.components.style.I18nDeathReason._replace (Runtime class dictionary)
- gui.battle_results.components.style.I18nDeathReason - **DECLARES_PROPERTY** -> gui.battle_results.components.style.I18nDeathReason.prefix (Runtime property descriptor)
- gui.battle_results.components.style.I18nDeathReason - **DECLARES_METHOD** -> gui.battle_results.components.style.I18nDeathReason._asdict (Runtime class dictionary)
- gui.battle_results.components.style.I18nDeathReason - **DECLARES_PROPERTY** -> gui.battle_results.components.style.I18nDeathReason.suffix (Runtime property descriptor)
- gui.battle_results.components.style.GroupMiddleLabelBlock - **INHERITS** -> gui.battle_results.components.base.DirectStatsItem (Runtime class __bases__)
- gui.battle_results.components.style.SlashedValuesBlock - **INHERITS** -> gui.battle_results.components.style.TwoItemsWithSlashBlock (Runtime class __bases__)
- gui.battle_results.components.style._SlashedValueItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.style._SlashedValueItem - **DECLARES_METHOD** -> gui.battle_results.components.style._SlashedValueItem._convert (Runtime class dictionary)
- gui.battle_results.components.style.TwoItemsWithSlashBlock - **INHERITS** -> gui.battle_results.components.base.StatsBlock (Runtime class __bases__)
- gui.battle_results.components.style.TwoItemsWithSlashBlock - **DECLARES_METHOD** -> gui.battle_results.components.style.TwoItemsWithSlashBlock.setRecord (Runtime class dictionary)
- gui.battle_results.components.style.TwoItemsWithSlashBlock - **DECLARES_METHOD** -> gui.battle_results.components.style.TwoItemsWithSlashBlock.clone (Runtime class dictionary)
- gui.battle_results.components.style._RedSlashedValuesMeta - **INHERITS** -> gui.battle_results.components.base.ListMeta (Runtime class __bases__)
- gui.battle_results.components.style._RedSlashedValuesMeta - **DECLARES_METHOD** -> gui.battle_results.components.style._RedSlashedValuesMeta.registerComponent (Runtime class dictionary)
- gui.battle_results.components.style._RedSlashedValuesMeta - **DECLARES_METHOD** -> gui.battle_results.components.style._RedSlashedValuesMeta.generateVO (Runtime class dictionary)
- gui.battle_results.components.style - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.battle_results.components.style - **IMPORTS** -> gui.battle_results.components.base (Runtime module namespace reference)
- gui.battle_results.components.style.EmptyStatRow - **INHERITS** -> gui.battle_results.components.style.StatRow (Runtime class __bases__)
- gui.battle_results.components.style - **IMPORTS** -> gui.Scaleform.settings (Runtime module namespace reference)
- gui.battle_results.components.style._SlashedValuesMeta - **INHERITS** -> gui.battle_results.components.base.ListMeta (Runtime class __bases__)
- gui.battle_results.components.style._SlashedValuesMeta - **DECLARES_METHOD** -> gui.battle_results.components.style._SlashedValuesMeta.registerComponent (Runtime class dictionary)
- gui.battle_results.components.style._SlashedValuesMeta - **DECLARES_METHOD** -> gui.battle_results.components.style._SlashedValuesMeta.generateVO (Runtime class dictionary)
- gui.battle_results.components.style.XpStatsItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.style.XpStatsItem - **DECLARES_METHOD** -> gui.battle_results.components.style.XpStatsItem._convert (Runtime class dictionary)
- gui.battle_results.components.style.MetersToKillometersItem - **INHERITS** -> gui.battle_results.components.base.StatsItem (Runtime class __bases__)
- gui.battle_results.components.style.MetersToKillometersItem - **DECLARES_METHOD** -> gui.battle_results.components.style.MetersToKillometersItem._convert (Runtime class dictionary)
- gui.battle_results.components.style - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)