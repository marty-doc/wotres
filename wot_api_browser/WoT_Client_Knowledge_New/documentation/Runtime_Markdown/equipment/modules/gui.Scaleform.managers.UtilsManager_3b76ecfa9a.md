# gui.Scaleform.managers.UtilsManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.Scaleform.managers.UtilsManager
- **Objects:** 84
- **Updated:** 2026-12-02 11:03:47

## Objects

### gui.Scaleform.managers.UtilsManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/managers/UtilsManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BW_TO_SCALEFORM", 
    "BigWorld", 
    "GUI_NATIONS", 
    "HOURS_IN_DAY", 
    "ImageUrlProperties", 
    "KEY_NONE", 
    "Keys", 
    "MENU", 
    "MINUTES_IN_HOUR", 
    "MappingType", 
    "ONE_SECOND", 
    "SCALEFORM_TO_BW", 
    "SECONDS_IN_MINUTE", 
    "TextManager", 
    "UtilsManager", 
    "UtilsManagerMeta", 
    "absolute_import", 
    "calendar", 
    "canGetVirtualKey", 
    "getAbsoluteUrl", 
    "getClientLanguage", 
    "i18n", 
    "nations", 
    "utils"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.HOURS_IN_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

24

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.ImageUrlProperties

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.KEY_NONE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU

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

### gui.Scaleform.managers.UtilsManager.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Battle Logic, Hangar and Garage, Missions and Objectives

### gui.Scaleform.managers.UtilsManager.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.Scaleform.managers.UtilsManager.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Missions and Objectives, Hangar and Garage

### gui.Scaleform.managers.UtilsManager.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.Scaleform.managers.UtilsManager.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.Scaleform.managers.UtilsManager.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Battle Logic

### gui.Scaleform.managers.UtilsManager.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Battle Logic

### gui.Scaleform.managers.UtilsManager.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.Scaleform.managers.UtilsManager.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Vehicles, Hangar and Garage

### gui.Scaleform.managers.UtilsManager.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.MENU"
}

**Additional Topics:** User Interface, Vehicles

### gui.Scaleform.managers.UtilsManager.MINUTES_IN_HOUR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.MappingType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "MAPVK_VK_TO_CHAR", 
    "MAPVK_VK_TO_VSC", 
    "MAPVK_VSC_TO_VK", 
    "MAPVK_VSC_TO_VK_EX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.ONE_SECOND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.SECONDS_IN_MINUTE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.TextManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_dispose", 
    "getTextStyle"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.TextManagerMeta.TextManagerMeta"
  ]
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.TextManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.TextManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.TextManager.getTextStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.TextManager"
}

**Additional Topics:** User Interface, Vehicle Customization, Localization and Text

### gui.Scaleform.managers.UtilsManager.UtilsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_UtilsManager__isKeyboardKey", 
    "_UtilsManager__unregisterMrgs", 
    "_dispose", 
    "changeStringCasing", 
    "destroy", 
    "getAbsoluteUrl", 
    "getCharFromVirtualKey", 
    "getFirstDayOfWeek", 
    "getGUINations", 
    "getHtmlIconText", 
    "getMonthsNames", 
    "getNationIndices", 
    "getNationNames", 
    "getWeekDayNames", 
    "intToStringWithPrefixPatern", 
    "isTwelveHoursFormat", 
    "mapScaleformToVirtualKey", 
    "registerTextManager", 
    "textManager"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager._UtilsManager__isKeyboardKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.UtilsManager.UtilsManager._UtilsManager__unregisterMrgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.changeStringCasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, string, isUpper, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface, Damage and Destruction

### gui.Scaleform.managers.UtilsManager.UtilsManager.getAbsoluteUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, relativeUrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.getCharFromVirtualKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.getFirstDayOfWeek

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.getGUINations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.getHtmlIconText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, properties)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.UtilsManager.getMonthsNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, full, isUpper, isLower)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.getNationIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.getNationNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.getWeekDayNames

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.intToStringWithPrefixPatern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, count, fill)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.isTwelveHoursFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.mapScaleformToVirtualKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManager.registerTextManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashObject)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.UtilsManager.textManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManager"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "changeStringCasing", 
    "getAbsoluteUrl", 
    "getCharFromVirtualKey", 
    "getFirstDayOfWeek", 
    "getGUINations", 
    "getHtmlIconText", 
    "getMonthsNames", 
    "getNationIndices", 
    "getNationNames", 
    "getWeekDayNames", 
    "intToStringWithPrefixPatern", 
    "isTwelveHoursFormat", 
    "mapScaleformToVirtualKey"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.changeStringCasing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, string, isUpper, properties)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getAbsoluteUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, relativeUrl)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getCharFromVirtualKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getFirstDayOfWeek

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getGUINations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getHtmlIconText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, properties)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface, Localization and Text

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getMonthsNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, full, isUpper, isLower)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getNationIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getNationNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getWeekDayNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, full, isUpper, isLower)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.intToStringWithPrefixPatern

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, count, fill)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.isTwelveHoursFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.mapScaleformToVirtualKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.UtilsManager.UtilsManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.canGetVirtualKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.getAbsoluteUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (url)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.UtilsManager.getClientLanguage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Localization and Text

## Relationships

- gui.Scaleform.managers.UtilsManager.TextManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.TextManagerMeta.TextManagerMeta (Runtime class __bases__)
- gui.Scaleform.managers.UtilsManager.TextManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.TextManager.getTextStyle (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.TextManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.TextManager._dispose (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MappingType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.UtilsManager - **IMPORTS** -> gui.shared.utils (Runtime module namespace reference)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getAbsoluteUrl (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getCharFromVirtualKey (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.intToStringWithPrefixPatern (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getMonthsNames (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getGUINations (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getNationNames (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getFirstDayOfWeek (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.mapScaleformToVirtualKey (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getNationIndices (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.isTwelveHoursFormat (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.changeStringCasing (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getWeekDayNames (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManagerMeta.getHtmlIconText (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.UtilsManagerMeta.UtilsManagerMeta (Runtime class __bases__)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.intToStringWithPrefixPatern (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.getMonthsNames (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.getGUINations (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.getFirstDayOfWeek (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.getCharFromVirtualKey (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.registerTextManager (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager._dispose (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.changeStringCasing (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager._UtilsManager__unregisterMrgs (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.getAbsoluteUrl (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_PROPERTY** -> gui.Scaleform.managers.UtilsManager.UtilsManager.textManager (Runtime property descriptor)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.isTwelveHoursFormat (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.getNationNames (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.mapScaleformToVirtualKey (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.getNationIndices (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager._UtilsManager__isKeyboardKey (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.destroy (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.getWeekDayNames (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.UtilsManager - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.UtilsManager.getHtmlIconText (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.managers.UtilsManager - **IMPORTS** -> calendar (Runtime module namespace reference)
- gui.Scaleform.managers.UtilsManager - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.managers.UtilsManager.ImageUrlProperties - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.UtilsManager - **IMPORTS** -> Keys (Runtime module namespace reference)
- gui.Scaleform.managers.UtilsManager.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.nations (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.levels (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager.MENU - **DECLARES_METHOD** -> gui.Scaleform.managers.UtilsManager.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.managers.UtilsManager - **IMPORTS** -> BigWorld (Runtime module namespace reference)