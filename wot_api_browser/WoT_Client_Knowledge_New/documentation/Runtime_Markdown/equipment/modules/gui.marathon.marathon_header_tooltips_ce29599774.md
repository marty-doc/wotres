# gui.marathon.marathon_header_tooltips

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.marathon.marathon_header_tooltips
- **Objects:** 97
- **Updated:** 2026-12-02 11:14:38

## Objects

### gui.marathon.marathon_header_tooltips

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/marathon/marathon_header_tooltips.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BaseTooltip", 
    "CountdownHeaderTooltip", 
    "MENU", 
    "MarathonState", 
    "ONE_DAY", 
    "ONE_HOUR", 
    "ProgressHeaderTooltip", 
    "SimpleTextHeaderTooltip", 
    "TOOLTIPS", 
    "backport", 
    "getTimeStructInLocal", 
    "i18n", 
    "text_styles", 
    "time", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.BaseTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.BaseTooltip.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.BaseTooltip"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_CountdownHeaderTooltip__getFormattedTillTimeString", 
    "_CountdownHeaderTooltip__getTillTimeEnd", 
    "_CountdownHeaderTooltip__getTillTimeStart", 
    "create"
  ], 
  "bases": [
    "gui.marathon.marathon_header_tooltips.BaseTooltip"
  ]
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip._CountdownHeaderTooltip__getFormattedTillTimeString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip._CountdownHeaderTooltip__getTillTimeEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip._CountdownHeaderTooltip__getTillTimeStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU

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

### gui.marathon.marathon_header_tooltips.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.marathon.marathon_header_tooltips.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.marathon.marathon_header_tooltips.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.marathon.marathon_header_tooltips.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.marathon.marathon_header_tooltips.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.marathon.marathon_header_tooltips.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.marathon.marathon_header_tooltips.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.marathon.marathon_header_tooltips.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.marathon.marathon_header_tooltips.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage, Missions and Objectives

### gui.marathon.marathon_header_tooltips.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.marathon.marathon_header_tooltips.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** Missions and Objectives, User Interface, Hangar and Garage

### gui.marathon.marathon_header_tooltips.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.marathon.marathon_header_tooltips.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.marathon.marathon_header_tooltips.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** Battle Logic, User Interface

### gui.marathon.marathon_header_tooltips.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** Battle Logic, User Interface

### gui.marathon.marathon_header_tooltips.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.marathon.marathon_header_tooltips.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** Vehicles, User Interface, Hangar and Garage

### gui.marathon.marathon_header_tooltips.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.marathon.marathon_header_tooltips.MarathonState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DISABLED", 
    "DISABLED_STATE", 
    "ENABLED_STATE", 
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "SUSPENDED", 
    "UNKNOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.ONE_HOUR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3600

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.ProgressHeaderTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_ProgressHeaderTooltip__getProgressInDays", 
    "create"
  ], 
  "bases": [
    "gui.marathon.marathon_header_tooltips.BaseTooltip"
  ]
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.ProgressHeaderTooltip._ProgressHeaderTooltip__getProgressInDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.ProgressHeaderTooltip"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.ProgressHeaderTooltip.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.ProgressHeaderTooltip"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.SimpleTextHeaderTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "create"
  ], 
  "bases": [
    "gui.marathon.marathon_header_tooltips.BaseTooltip"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.marathon.marathon_header_tooltips.SimpleTextHeaderTooltip.create

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.SimpleTextHeaderTooltip"
}

**Additional Topics:** User Interface, Localization and Text

### gui.marathon.marathon_header_tooltips.TOOLTIPS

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

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.marathon.marathon_header_tooltips.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.marathon.marathon_header_tooltips.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_header_tooltips.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.marathon.marathon_header_tooltips.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.marathon.marathon_header_tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Vehicles

### gui.marathon.marathon_header_tooltips.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface

### gui.marathon.marathon_header_tooltips.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_header_tooltips.TOOLTIPS"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.marathon.marathon_header_tooltips.getTimeStructInLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.marathon.marathon_header_tooltips.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.level (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.TOOLTIPS - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.ProgressHeaderTooltip - **INHERITS** -> gui.marathon.marathon_header_tooltips.BaseTooltip (Runtime class __bases__)
- gui.marathon.marathon_header_tooltips.ProgressHeaderTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.ProgressHeaderTooltip._ProgressHeaderTooltip__getProgressInDays (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.ProgressHeaderTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.ProgressHeaderTooltip.create (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.header_level (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.browser_customtitle (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.nations (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.tank_params (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.datetime_months_full (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.contextmenu (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.tankmen (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.internetProviderTariff (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.denunciation (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.datetime_months (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.classesShort (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.loading_battletypes (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.internetProviderName (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.levels_roman (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.levels (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.datetime_months_short (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.header_vehicletype (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MENU - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip - **INHERITS** -> gui.marathon.marathon_header_tooltips.BaseTooltip (Runtime class __bases__)
- gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip._CountdownHeaderTooltip__getTillTimeEnd (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip.create (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip._CountdownHeaderTooltip__getFormattedTillTimeString (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.CountdownHeaderTooltip._CountdownHeaderTooltip__getTillTimeStart (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips.MarathonState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.marathon.marathon_header_tooltips.SimpleTextHeaderTooltip - **INHERITS** -> gui.marathon.marathon_header_tooltips.BaseTooltip (Runtime class __bases__)
- gui.marathon.marathon_header_tooltips.SimpleTextHeaderTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.SimpleTextHeaderTooltip.create (Runtime class dictionary)
- gui.marathon.marathon_header_tooltips - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.marathon.marathon_header_tooltips - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.marathon.marathon_header_tooltips - **IMPORTS** -> time (Runtime module namespace reference)
- gui.marathon.marathon_header_tooltips - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.marathon.marathon_header_tooltips.BaseTooltip - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_header_tooltips.BaseTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_header_tooltips.BaseTooltip.create (Runtime class dictionary)