# gui.Scaleform

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform
- **Objects:** 71
- **Updated:** 2026-12-02 11:00:40

## Objects

### gui.Scaleform

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "BUTTON_FILTER_ICONS_DIR_PARH", 
    "CUSTOMIZATION_TYPES_ICONS_DIR_PATH", 
    "DEFAULT_VIDEO_BUFFERING_TIME", 
    "ISystemMessages", 
    "ITechTreeEventsListener", 
    "LEVEL_FILTER_ICONS_DIR_PARH", 
    "MENU", 
    "NATION_FILTER_ICONS_DIR_PATH", 
    "SCALEFORM_SUPPORT", 
    "SCALEFORM_SWF_PATH_V3", 
    "SystemMessagesInterface", 
    "VEHICLE_TYPES_ICONS_DIR_PATH", 
    "Waiting", 
    "_Scaleform", 
    "absolute_import", 
    "app_factory", 
    "battle_entry", 
    "daapi", 
    "flash_wrapper", 
    "framework", 
    "genConsts", 
    "getButtonsAssetPath", 
    "getCustomizationTypeAssetPath", 
    "getLevelsAssetPath", 
    "getNationsFilterAssetPath", 
    "getNecessaryArenaFrameName", 
    "getPathForFlash", 
    "getScaleformConfig", 
    "getVehicleTypeAssetPath", 
    "lobby_entry", 
    "locale", 
    "managers", 
    "os", 
    "required_libraries_config", 
    "settings", 
    "waiting_worker"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.BUTTON_FILTER_ICONS_DIR_PARH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/library/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.CUSTOMIZATION_TYPES_ICONS_DIR_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/filters/customization/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, File System and Packages, Hangar and Garage

### gui.Scaleform.DEFAULT_VIDEO_BUFFERING_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.Scaleform.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration

### gui.Scaleform.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.Scaleform.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.Scaleform.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.Scaleform.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.Scaleform.ITechTreeEventsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "actions", 
    "fini", 
    "getActiveAction", 
    "getFinishTime", 
    "getNations", 
    "getTimeTillEnd", 
    "getUserName", 
    "getVehicles", 
    "hasActiveAction", 
    "init", 
    "onEventsUpdated", 
    "onSettingsChanged", 
    "setNationViewed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.ITechTreeEventsListener.actions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.ITechTreeEventsListener.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.ITechTreeEventsListener.getActiveAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.ITechTreeEventsListener.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.ITechTreeEventsListener.getNations

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.ITechTreeEventsListener.getTimeTillEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.ITechTreeEventsListener.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.ITechTreeEventsListener.getVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, Vehicles

### gui.Scaleform.ITechTreeEventsListener.hasActiveAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.ITechTreeEventsListener.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables

### gui.Scaleform.ITechTreeEventsListener.setNationViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nationID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.ITechTreeEventsListener"
}

**Additional Topics:** Events and Handlers

### gui.Scaleform.LEVEL_FILTER_ICONS_DIR_PARH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/filters/levels/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU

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

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.Scaleform.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.Scaleform.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.Scaleform.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Hangar and Garage

### gui.Scaleform.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Hangar and Garage

### gui.Scaleform.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.MENU"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.Scaleform.NATION_FILTER_ICONS_DIR_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/filters/nations/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### gui.Scaleform.SCALEFORM_SUPPORT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.SCALEFORM_SWF_PATH_V3

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/flash

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### gui.Scaleform.VEHICLE_TYPES_ICONS_DIR_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/filters/tanks/

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Vehicles

### gui.Scaleform.getButtonsAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### gui.Scaleform.getCustomizationTypeAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, File System and Packages, Hangar and Garage

### gui.Scaleform.getLevelsAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### gui.Scaleform.getNationsFilterAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### gui.Scaleform.getNecessaryArenaFrameName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.Scaleform.getPathForFlash

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.getScaleformConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.Scaleform.getVehicleTypeAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, Vehicles

## Relationships

- gui.Scaleform - **IMPORTS** -> gui.Scaleform.genConsts (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.managers (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.locale (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.battle_entry (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.Waiting (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.SystemMessagesInterface (Runtime module namespace reference)
- gui.Scaleform.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.ISystemMessages - **DECLARES_METHOD** -> gui.Scaleform.ISystemMessages.init (Runtime class dictionary)
- gui.Scaleform.ISystemMessages - **DECLARES_PROPERTY** -> gui.Scaleform.ISystemMessages.proto (Runtime property descriptor)
- gui.Scaleform.ISystemMessages - **DECLARES_METHOD** -> gui.Scaleform.ISystemMessages.destroy (Runtime class dictionary)
- gui.Scaleform.ISystemMessages - **DECLARES_METHOD** -> gui.Scaleform.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.Scaleform.ISystemMessages - **DECLARES_METHOD** -> gui.Scaleform.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.Scaleform.ITechTreeEventsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.ITechTreeEventsListener.getActiveAction (Runtime class dictionary)
- gui.Scaleform.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.ITechTreeEventsListener.setNationViewed (Runtime class dictionary)
- gui.Scaleform.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.ITechTreeEventsListener.getFinishTime (Runtime class dictionary)
- gui.Scaleform.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.ITechTreeEventsListener.getVehicles (Runtime class dictionary)
- gui.Scaleform.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.ITechTreeEventsListener.getNations (Runtime class dictionary)
- gui.Scaleform.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.ITechTreeEventsListener.hasActiveAction (Runtime class dictionary)
- gui.Scaleform.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.ITechTreeEventsListener.fini (Runtime class dictionary)
- gui.Scaleform.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.ITechTreeEventsListener.init (Runtime class dictionary)
- gui.Scaleform.ITechTreeEventsListener - **DECLARES_PROPERTY** -> gui.Scaleform.ITechTreeEventsListener.actions (Runtime property descriptor)
- gui.Scaleform.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.ITechTreeEventsListener.getTimeTillEnd (Runtime class dictionary)
- gui.Scaleform.ITechTreeEventsListener - **DECLARES_METHOD** -> gui.Scaleform.ITechTreeEventsListener.getUserName (Runtime class dictionary)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.app_factory (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.framework (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.settings (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.lobby_entry (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.waiting_worker (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.daapi (Runtime module namespace reference)
- gui.Scaleform.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.nations (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.levels (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.MENU - **DECLARES_METHOD** -> gui.Scaleform.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.flash_wrapper (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> gui.Scaleform.required_libraries_config (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> _Scaleform (Runtime module namespace reference)
- gui.Scaleform - **IMPORTS** -> os (Runtime module namespace reference)