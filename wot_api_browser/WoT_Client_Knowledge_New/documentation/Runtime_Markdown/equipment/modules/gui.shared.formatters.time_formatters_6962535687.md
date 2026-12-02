# gui.shared.formatters.time_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.formatters.time_formatters
- **Objects:** 57
- **Updated:** 2026-12-02 11:16:29

## Objects

### gui.shared.formatters.time_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/formatters/time_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "GameSeasonType", 
    "MENU", 
    "RentDurationKeys", 
    "RentLeftFormatter", 
    "SeasonRentDuration", 
    "_SEASON_TYPE_KEY", 
    "absolute_import", 
    "backport", 
    "defaultFormatter", 
    "division", 
    "formatDate", 
    "formatTime", 
    "getDateFromSeasonID", 
    "getDueDateOrTimeStr", 
    "getTillTimeByResource", 
    "getTimeDurationStr", 
    "getTimeLeftInfo", 
    "getTimeLeftStr", 
    "i18n", 
    "math", 
    "time", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.GameSeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "COMP7", 
    "EPIC", 
    "EVENT_BATTLES", 
    "GRINCH", 
    "MAPBOX", 
    "NONE", 
    "RANKED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.time_formatters.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.time_formatters.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.time_formatters.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.time_formatters.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.time_formatters.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.time_formatters.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.time_formatters.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.shared.formatters.time_formatters.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### gui.shared.formatters.time_formatters.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.shared.formatters.time_formatters.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### gui.shared.formatters.time_formatters.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.formatters.time_formatters.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.formatters.time_formatters.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.formatters.time_formatters.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.formatters.time_formatters.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.formatters.time_formatters.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.shared.formatters.time_formatters.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.shared.formatters.time_formatters.RentDurationKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLES", 
    "CYCLE", 
    "CYCLES", 
    "DAYS", 
    "HOURS", 
    "MINUTES", 
    "SEASON", 
    "TIME", 
    "WINS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.RentLeftFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getRentBattlesLeftStr", 
    "getRentLeftStr", 
    "getRentRankedSeasonLeftStr", 
    "getRentSeasonLeftStr", 
    "getRentTimeLeftStr", 
    "getRentWinsLeftStr", 
    "getUntilTimeLeftStr"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.RentLeftFormatter.getRentBattlesLeftStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.RentLeftFormatter"
}

**Additional Topics:** Battle Logic, User Interface

### gui.shared.formatters.time_formatters.RentLeftFormatter.getRentLeftStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.RentLeftFormatter"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.RentLeftFormatter.getRentRankedSeasonLeftStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentData, timeStyle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.RentLeftFormatter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.shared.formatters.time_formatters.RentLeftFormatter.getRentSeasonLeftStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.RentLeftFormatter"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.RentLeftFormatter.getRentTimeLeftStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.RentLeftFormatter"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.RentLeftFormatter.getRentWinsLeftStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.RentLeftFormatter"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.RentLeftFormatter.getUntilTimeLeftStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.formatters.time_formatters.RentLeftFormatter"
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.SeasonRentDuration

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ENTIRE_SEASON", 
    "SEASON_CYCLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.defaultFormatter

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.formatDate

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dateFormat, timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.formatTime

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.getDateFromSeasonID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seasonID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.getDueDateOrTimeStr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.getTillTimeByResource

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.shared.formatters.time_formatters.getTimeDurationStr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.getTimeLeftInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.shared.formatters.time_formatters.getTimeLeftStr

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.shared.formatters.time_formatters - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.shared.formatters.time_formatters - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.shared.formatters.time_formatters - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.formatters.time_formatters.RentLeftFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.time_formatters.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.RentLeftFormatter.getRentWinsLeftStr (Runtime class dictionary)
- gui.shared.formatters.time_formatters.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.RentLeftFormatter.getRentRankedSeasonLeftStr (Runtime class dictionary)
- gui.shared.formatters.time_formatters.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.RentLeftFormatter.getRentLeftStr (Runtime class dictionary)
- gui.shared.formatters.time_formatters.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.RentLeftFormatter.getRentTimeLeftStr (Runtime class dictionary)
- gui.shared.formatters.time_formatters.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.RentLeftFormatter.getUntilTimeLeftStr (Runtime class dictionary)
- gui.shared.formatters.time_formatters.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.RentLeftFormatter.getRentSeasonLeftStr (Runtime class dictionary)
- gui.shared.formatters.time_formatters.RentLeftFormatter - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.RentLeftFormatter.getRentBattlesLeftStr (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.header_level (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.browser_customtitle (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.nations (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.tank_params (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.datetime_months_full (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.contextmenu (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.tankmen (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.internetProviderTariff (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.denunciation (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.datetime_months (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.classesShort (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.loading_battletypes (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.internetProviderName (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.levels_roman (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.levels (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.datetime_months_short (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.header_vehicletype (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.shared.formatters.time_formatters.MENU - **DECLARES_METHOD** -> gui.shared.formatters.time_formatters.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.shared.formatters.time_formatters - **IMPORTS** -> time (Runtime module namespace reference)
- gui.shared.formatters.time_formatters.SeasonRentDuration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.time_formatters.GameSeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.time_formatters.RentDurationKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.formatters.time_formatters - **IMPORTS** -> math (Runtime module namespace reference)