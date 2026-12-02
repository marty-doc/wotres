# gui.Scaleform.daapi.view.lobby.store.actions_formatters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.store.actions_formatters
- **Objects:** 91
- **Updated:** 2026-12-02 11:02:08

## Objects

### gui.Scaleform.daapi.view.lobby.store.actions_formatters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/store/actions_formatters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "ACTIONS_SIZE", 
    "ActionCardFormatter", 
    "ActionComposer", 
    "ActionsBuilder", 
    "ComingSoonCardFormatter", 
    "HeroCardFormatter", 
    "MENU", 
    "NormalCardFormatter", 
    "QUESTS", 
    "STORE_CONSTANTS", 
    "SmallCardFormatter", 
    "_ACTIONS_PRIORITY_LEVEL", 
    "_ACTIONS_PRIORITY_MAPPING", 
    "_FORMATING_FIELDS", 
    "_INTERSECTED_ACTIONS_LIST", 
    "_LAYOUT_TEMPLATE_FIELDS", 
    "_VISIBLE_CARDS", 
    "_dumpLayoutSkeleton", 
    "_getNewActiveActionsCounter", 
    "_ltf", 
    "_pl", 
    "absolute_import", 
    "findFirst", 
    "getActionInfoData", 
    "getActiveActions", 
    "getAllActionsInfoIterator", 
    "getAnnouncedActionInfo", 
    "getNewActiveActions", 
    "i18n", 
    "methodcaller", 
    "visitEventGUI"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ACTIONS_SIZE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COMING_SOON", 
    "HERO", 
    "NORMAL", 
    "SMALL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getDescription", 
    "_getExtras", 
    "_getHeaderData", 
    "_getTableData", 
    "_packGui", 
    "discount", 
    "format"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter._getExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter._getTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter._packGui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ActionComposer__composeCollections", 
    "_ActionComposer__compositionRules", 
    "add", 
    "getActions"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer._ActionComposer__composeCollections

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ActionsBuilder__setVisualPriority", 
    "createLayoutTemplate", 
    "format", 
    "getAllVisibleDiscounts", 
    "getSuitableFormatter", 
    "markVisited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder._ActionsBuilder__setVisualPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder.createLayoutTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, allCards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actions, entities, announced)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder.getAllVisibleDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder.getSuitableFormatter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder.markVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ComingSoonCardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getExtras", 
    "_getHeaderData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ComingSoonCardFormatter._getExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ComingSoonCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.ComingSoonCardFormatter._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ComingSoonCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getDescription", 
    "_getExtras", 
    "_packGui"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter._getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter._getExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter._packGui

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU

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

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.NormalCardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getExtras", 
    "_getHeaderData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.NormalCardFormatter._getExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.NormalCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.NormalCardFormatter._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.NormalCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1730, 
  "attribute_names": [
    "ACTION_AUTO_BERTHSPRICES", 
    "ACTION_AUTO_CALENDAR", 
    "ACTION_AUTO_CHANGEROLECOST", 
    "ACTION_AUTO_CLANCREATIONCOST", 
    "ACTION_AUTO_CREDITSDROPSKILLSCOST", 
    "ACTION_AUTO_CREDITSTANKMANCOST", 
    "ACTION_AUTO_DROPSKILLS_MIXED", 
    "ACTION_AUTO_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_EQUIPMENT_MIXED", 
    "ACTION_AUTO_EXCHANGERATE", 
    "ACTION_AUTO_FEMALEPASSPORTCHANGECOST", 
    "ACTION_AUTO_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_AUTO_FREEXPTOTMANXPRATE", 
    "ACTION_AUTO_GOLDDROPSKILLSCOST", 
    "ACTION_AUTO_GOLDTANKMANCOST", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICE", 
    "ACTION_AUTO_MUL_EQUIPMENTPRICEALL", 
    "ACTION_AUTO_MUL_GOODIEPRICE", 
    "ACTION_AUTO_MUL_GOODIEPRICEALL", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICE", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEALL", 
    "ACTION_AUTO_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_AUTO_MUL_SHELLPRICE", 
    "ACTION_AUTO_MUL_SHELLPRICEALL", 
    "ACTION_AUTO_PAIDREMOVALCOST", 
    "ACTION_AUTO_PASSPORTCHANGECOST", 
    "ACTION_AUTO_PREMIUMPACKET14COST", 
    "ACTION_AUTO_PREMIUMPACKET180COST", 
    "ACTION_AUTO_PREMIUMPACKET1COST", 
    "ACTION_AUTO_PREMIUMPACKET30COST", 
    "ACTION_AUTO_PREMIUMPACKET360COST", 
    "ACTION_AUTO_PREMIUMPACKET3COST", 
    "ACTION_AUTO_PREMIUMPACKET7COST", 
    "ACTION_AUTO_PREMIUMPACKET90COST", 
    "ACTION_AUTO_SET_EQUIPMENTPRICE", 
    "ACTION_AUTO_SET_GOODIEPRICE", 
    "ACTION_AUTO_SET_OPTIONALDEVICEPRICE", 
    "ACTION_AUTO_SET_PRICEGROUPPRICE", 
    "ACTION_AUTO_SET_SHELLPRICE", 
    "ACTION_AUTO_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_AUTO_SHELL_MIXED", 
    "ACTION_AUTO_SLOTSPRICES", 
    "ACTION_AUTO_TANKMEN_MIXED", 
    "ACTION_AUTO_TRADEINSELLPRICEFACTOR", 
    "ACTION_AUTO_VEHICLEBUYPRICE", 
    "ACTION_AUTO_VEHICLERENTPRICE", 
    "ACTION_AUTO_WINXPFACTORMODE_ALWAYS", 
    "ACTION_AUTO_WINXPFACTORMODE_DAILY", 
    "ACTION_BOOSTER_BOOSTER_CREDITS", 
    "ACTION_BOOSTER_BOOSTER_CREW_XP", 
    "ACTION_BOOSTER_BOOSTER_FREE_XP", 
    "ACTION_BOOSTER_BOOSTER_REPAIR", 
    "ACTION_BOOSTER_BOOSTER_XP", 
    "ACTION_BUTTON_BERTHSPRICES", 
    "ACTION_BUTTON_CALENDAR", 
    "ACTION_BUTTON_CHANGEROLECOST", 
    "ACTION_BUTTON_CLANCREATIONCOST", 
    "ACTION_BUTTON_CREDITSDROPSKILLSCOST", 
    "ACTION_BUTTON_CREDITSTANKMANCOST", 
    "ACTION_BUTTON_DROPSKILLS_MIXED", 
    "ACTION_BUTTON_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_EQUIPMENT_MIXED", 
    "ACTION_BUTTON_EXCHANGERATE", 
    "ACTION_BUTTON_FEMALEPASSPORTCHANGECOST", 
    "ACTION_BUTTON_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_BUTTON_FREEXPTOTMANXPRATE", 
    "ACTION_BUTTON_GOLDDROPSKILLSCOST", 
    "ACTION_BUTTON_GOLDTANKMANCOST", 
    "ACTION_BUTTON_MUL_EQUIPMENTPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICE", 
    "ACTION_BUTTON_MUL_GOODIEPRICEALL", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICE", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEALL", 
    "ACTION_BUTTON_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_BUTTON_MUL_SHELLPRICE", 
    "ACTION_BUTTON_PAIDREMOVALCOST", 
    "ACTION_BUTTON_PASSPORTCHANGECOST", 
    "ACTION_BUTTON_PREMIUMPACKET_CONTINUE", 
    "ACTION_BUTTON_PREMIUMPACKET_NEW", 
    "ACTION_BUTTON_SET_EQUIPMENTPRICE", 
    "ACTION_BUTTON_SET_GOODIEPRICE", 
    "ACTION_BUTTON_SET_OPTIONALDEVICEPRICE", 
    "ACTION_BUTTON_SET_PRICEGROUPPRICE", 
    "ACTION_BUTTON_SET_SHELLPRICE", 
    "ACTION_BUTTON_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_BUTTON_SHELL_MIXED", 
    "ACTION_BUTTON_SLOTSPRICES", 
    "ACTION_BUTTON_TANKMEN_MIXED", 
    "ACTION_BUTTON_TRADEINSELLPRICEFACTOR", 
    "ACTION_BUTTON_VEHICLEBUYPRICE", 
    "ACTION_BUTTON_VEHICLERENTPRICE", 
    "ACTION_BUTTON_WINXPFACTORMODE_ALWAYS", 
    "ACTION_BUTTON_WINXPFACTORMODE_DAILY", 
    "ACTION_CHAIN_HINT_CAMOUFLAGES", 
    "ACTION_CHAIN_HINT_CHANGEDOCUMENTS", 
    "ACTION_CHAIN_HINT_CHANGEROLEDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_CREWRETRAINING", 
    "ACTION_CHAIN_HINT_CUSTOMIZATION", 
    "ACTION_CHAIN_HINT_DROPSKILLS", 
    "ACTION_CHAIN_HINT_EMBLEMS", 
    "ACTION_CHAIN_HINT_INSCRIPTIONS", 
    "ACTION_CHAIN_HINT_OPENCREWBOOKS", 
    "ACTION_CHAIN_HINT_OPENPERSONALCASE", 
    "ACTION_CHAIN_HINT_PREMDAYS", 
    "ACTION_CHAIN_HINT_REMOVALCOST", 
    "ACTION_CHAIN_HINT_RETRAININGDISCOUNTAVAILABLE", 
    "ACTION_CHAIN_HINT_SHELLSPRICE", 
    "ACTION_CHAIN_HINT_WINXPFACTORMODE", 
    "ACTION_COMINGSOON_LABEL", 
    "ACTION_COMINGSOON_TIME", 
    "ACTION_DISCOUNT_DISCOUNTTEXT", 
    "ACTION_DISCOUNT_DISCOUNTUPTOTEXT", 
    "ACTION_DISCOUNT_MODIFIER", 
    "ACTION_DISCOUNT_MORE", 
    "ACTION_DISCOUNT_PERCENT", 
    "ACTION_DISCOUNT_TRADEINLABELTEXT", 
    "ACTION_DISCOUNT_XP", 
    "ACTION_EMPTY_BTNLABEL", 
    "ACTION_EMPTY_INFO", 
    "ACTION_ENUM", 
    "ACTION_EXCHANGERATE_GOLD2CREDIT", 
    "ACTION_FULL_BERTHSPRICES", 
    "ACTION_FULL_CALENDAR", 
    "ACTION_FULL_CHANGEROLECOST", 
    "ACTION_FULL_CLANCREATIONCOST", 
    "ACTION_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_FULL_CREDITSTANKMANCOST", 
    "ACTION_FULL_DROPSKILLS_MIXED", 
    "ACTION_FULL_EXCHANGERATE", 
    "ACTION_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_FULL_GOLDTANKMANCOST", 
    "ACTION_FULL_MUL_SHELLPRICE", 
    "ACTION_FULL_PAIDREMOVALCOST", 
    "ACTION_FULL_PASSPORTCHANGECOST", 
    "ACTION_FULL_PREMIUMPACKET14COST", 
    "ACTION_FULL_PREMIUMPACKET180COST", 
    "ACTION_FULL_PREMIUMPACKET1COST", 
    "ACTION_FULL_PREMIUMPACKET30COST", 
    "ACTION_FULL_PREMIUMPACKET360COST", 
    "ACTION_FULL_PREMIUMPACKET3COST", 
    "ACTION_FULL_PREMIUMPACKET7COST", 
    "ACTION_FULL_PREMIUMPACKET90COST", 
    "ACTION_FULL_SET_SHELLPRICE", 
    "ACTION_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_FULL_SHELL_MIXED", 
    "ACTION_FULL_SLOTSPRICES", 
    "ACTION_FULL_TANKMEN_MIXED", 
    "ACTION_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_FULL_VEHICLEBUYPRICE", 
    "ACTION_FULL_VEHICLERENTPRICE", 
    "ACTION_FULL_WINXPFACTORMODE_ALWAYS", 
    "ACTION_FULL_WINXPFACTORMODE_DAILY", 
    "ACTION_HERO_FULL_BERTHSPRICES", 
    "ACTION_HERO_FULL_CALENDAR", 
    "ACTION_HERO_FULL_CHANGEROLECOST", 
    "ACTION_HERO_FULL_CLANCREATIONCOST", 
    "ACTION_HERO_FULL_CREDITSDROPSKILLSCOST", 
    "ACTION_HERO_FULL_DROPSKILLS_MIXED", 
    "ACTION_HERO_FULL_EXCHANGERATE", 
    "ACTION_HERO_FULL_FEMALEPASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_HERO_FULL_FREEXPTOTMANXPRATE", 
    "ACTION_HERO_FULL_GOLDDROPSKILLSCOST", 
    "ACTION_HERO_FULL_MUL_SHELLPRICE", 
    "ACTION_HERO_FULL_PAIDREMOVALCOST", 
    "ACTION_HERO_FULL_PASSPORTCHANGECOST", 
    "ACTION_HERO_FULL_PREMIUMPACKET14COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET180COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET1COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET30COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET360COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET3COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET7COST", 
    "ACTION_HERO_FULL_PREMIUMPACKET90COST", 
    "ACTION_HERO_FULL_SET_SHELLPRICE", 
    "ACTION_HERO_FULL_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_HERO_FULL_SHELL_MIXED", 
    "ACTION_HERO_FULL_SLOTSPRICES", 
    "ACTION_HERO_FULL_TANKMEN_MIXED", 
    "ACTION_HERO_FULL_TRADEINSELLPRICEFACTOR", 
    "ACTION_LABEL_BATTLEQUESTS", 
    "ACTION_MORE_TYPE_CUSTOMIZATIONS", 
    "ACTION_MORE_TYPE_EQUIPMENT", 
    "ACTION_MORE_TYPE_GOODIES", 
    "ACTION_MORE_TYPE_OPTIONALDEVICES", 
    "ACTION_MORE_TYPE_VEHICLES", 
    "ACTION_SHORT_BERTHSPRICES", 
    "ACTION_SHORT_CHANGEROLECOST", 
    "ACTION_SHORT_CLANCREATIONCOST", 
    "ACTION_SHORT_CREDITSDROPSKILLSCOST", 
    "ACTION_SHORT_CREDITSTANKMANCOST", 
    "ACTION_SHORT_DROPSKILLS_MIXED", 
    "ACTION_SHORT_EQUIPMENT_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_EQUIPMENT_MIXED", 
    "ACTION_SHORT_EXCHANGERATE", 
    "ACTION_SHORT_FEMALEPASSPORTCHANGECOST", 
    "ACTION_SHORT_FREEXPCONVERSIONDISCRECITY", 
    "ACTION_SHORT_FREEXPTOTMANXPRATE", 
    "ACTION_SHORT_GOLDDROPSKILLSCOST", 
    "ACTION_SHORT_GOLDTANKMANCOST", 
    "ACTION_SHORT_MUL_EQUIPMENTPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICE", 
    "ACTION_SHORT_MUL_GOODIEPRICEALL", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_MUL_OPTIONALDEVICEPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICE", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEALL", 
    "ACTION_SHORT_MUL_PRICEGROUPPRICEBYTAG", 
    "ACTION_SHORT_MUL_SHELLPRICE", 
    "ACTION_SHORT_PAIDREMOVALCOST", 
    "ACTION_SHORT_PASSPORTCHANGECOST", 
    "ACTION_SHORT_PREMIUMPACKET14COST", 
    "ACTION_SHORT_PREMIUMPACKET180COST", 
    "ACTION_SHORT_PREMIUMPACKET1COST", 
    "ACTION_SHORT_PREMIUMPACKET30COST", 
    "ACTION_SHORT_PREMIUMPACKET360COST", 
    "ACTION_SHORT_PREMIUMPACKET3COST", 
    "ACTION_SHORT_PREMIUMPACKET7COST", 
    "ACTION_SHORT_PREMIUMPACKET90COST", 
    "ACTION_SHORT_SET_EQUIPMENTPRICE", 
    "ACTION_SHORT_SET_GOODIEPRICE", 
    "ACTION_SHORT_SET_OPTIONALDEVICEPRICE", 
    "ACTION_SHORT_SET_PRICEGROUPPRICE", 
    "ACTION_SHORT_SET_SHELLPRICE", 
    "ACTION_SHORT_SHELL_CREDITSPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_GOLDPRICEMULTIPLIER", 
    "ACTION_SHORT_SHELL_MIXED", 
    "ACTION_SHORT_SLOTSPRICES", 
    "ACTION_SHORT_TANKMEN_MIXED", 
    "ACTION_SHORT_TRADEINSELLPRICEFACTOR", 
    "ACTION_SHORT_VEHICLEBUYPRICE_MORE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_ONE", 
    "ACTION_SHORT_VEHICLEBUYPRICE_TWO", 
    "ACTION_SHORT_VEHICLERENTPRICE_MORE", 
    "ACTION_SHORT_VEHICLERENTPRICE_ONE", 
    "ACTION_SHORT_VEHICLERENTPRICE_TWO", 
    "ACTION_SHORT_WINXPFACTORMODE_ALWAYS", 
    "ACTION_SHORT_WINXPFACTORMODE_DAILY", 
    "ACTION_TIME_FINISH", 
    "ACTION_TIME_LEFT", 
    "BATTLECONDITION_TASK_STATUS_DONE", 
    "BATTLECONDITION_TASK_STATUS_FAILED", 
    "BATTLEPROGRESS_AFTERBATTLERESULT", 
    "BATTLEPROGRESS_ALERTLABEL_REPAIRMODULES", 
    "BATTLEPROGRESS_ALERTLABEL_TITLE", 
    "BATTLEPROGRESS_DAMAGELEFT", 
    "BATTLEPROGRESS_KILLSLEFT", 
    "BATTLEPROGRESS_LIMITEDBYTIME", 
    "BATTLEPROGRESS_POSITION_ADVANTAGE", 
    "BATTLEPROGRESS_POSITION_LEFT", 
    "BATTLEPROGRESS_POSITION_SHORT", 
    "BONUSES_BOOSTERS_NAME", 
    "BONUSES_BPCOIN_DESCRIPTION", 
    "BONUSES_BPTALER_DESCRIPTION", 
    "BONUSES_COMPENSATION", 
    "BONUSES_COMPENSATION_BODY", 
    "BONUSES_COMPENSATION_HEADER", 
    "BONUSES_CREDITS_DESCRIPTION", 
    "BONUSES_CREWBOOK_TEXT", 
    "BONUSES_CREWSKIN_TEXT", 
    "BONUSES_CRYSTAL_DESCRIPTION", 
    "BONUSES_CUSTOMIZATION_VALUE", 
    "BONUSES_DISCOUNT_NAME", 
    "BONUSES_DOSSIER_ACHIVE", 
    "BONUSES_DOSSIER_BADGE", 
    "BONUSES_EQUIPCOIN_DESCRIPTION", 
    "BONUSES_EVENTCOIN_DESCRIPTION", 
    "BONUSES_FREEXPPERSONALRATE", 
    "BONUSES_FREEXP_DESCRIPTION", 
    "BONUSES_GOLDPERSONALRATE", 
    "BONUSES_GOLD_DESCRIPTION", 
    "BONUSES_ITEMS_NAME", 
    "BONUSES_ITEM_ADDITIONBONUS", 
    "BONUSES_ITEM_BERTHS", 
    "BONUSES_ITEM_CREDITSFACTOR", 
    "BONUSES_ITEM_CREWSKIN", 
    "BONUSES_ITEM_FREEXPFACTOR", 
    "BONUSES_ITEM_PREMIUM", 
    "BONUSES_ITEM_PREMIUMPLUS", 
    "BONUSES_ITEM_SLOTS", 
    "BONUSES_ITEM_TANKMAN", 
    "BONUSES_ITEM_TANKMENXP", 
    "BONUSES_ITEM_TANKMENXPFACTOR", 
    "BONUSES_ITEM_TANKMEN_NO_SKILLS", 
    "BONUSES_ITEM_TANKMEN_WITH_SKILLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS.getActionDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS.getAddBottomVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, alliance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS.getDetailsDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleTypeName, keyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS.getTokenTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.STORE_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "ACTION_CARD_NORMAL_SELECT_FRAME_LABEL", 
    "ACTION_CARD_SMALL_SELECT_FRAME_LABEL", 
    "ACTION_EMPTY_LINKAGE", 
    "ALL_FILTER_NAME", 
    "ALL_KIND_FIT", 
    "ARMOR_PIERCING_CR_SHELL", 
    "ARMOR_PIERCING_SHELL", 
    "AT_SPG_FILTER_NAME", 
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_FILTER_VO_CLASS", 
    "BROCKEN_EXTRA_NAME", 
    "CHASSIS_MODULE_NAME", 
    "CREW_BOOKS", 
    "CREW_BOOK_FILTER_VO_CLASS", 
    "CURRENT_VEHICLE_ARTEFACT_FIT", 
    "CURRENT_VEHICLE_SHELL_FIT", 
    "ENGINE_MODULE_NAME", 
    "EQUIPMENT", 
    "EXT_FIT_ITEMS_FILTERS_VO_CLASS", 
    "FIT_ITEMS_FILTERS_VO_CLASS", 
    "FOR_BROCHURE_FIT", 
    "FOR_CREW_BOOK_FIT", 
    "FOR_CREW_FIT", 
    "FOR_EQUIPMENT_FIT", 
    "FOR_GUIDE_FIT", 
    "FOR_PERSONAL_BOOK_FIT", 
    "GUN_MODULE_NAME", 
    "HEAVY_TANK_FILTER_NAME", 
    "HIGH_EXPLOSIVE_SHELL", 
    "HOLLOW_CHARGE_SHELL", 
    "ICON_SIZE_LARGE", 
    "ICON_SIZE_MEDIUM", 
    "ICON_SIZE_SMALL", 
    "INVENTORY", 
    "INVENTORY_VEHICLE_SHELL_FIT", 
    "IN_HANGAR_EXTRA_NAME", 
    "LIGHT_TANK_FILTER_NAME", 
    "LOCKED_EXTRA_NAME", 
    "MEDIUM_TANK_FILTER_NAME", 
    "MODULE", 
    "MY_VEHICLES_ARTEFACT_FIT", 
    "MY_VEHICLES_SHELL_FIT", 
    "ON_VEHICLE_EXTRA_NAME", 
    "OPTIONAL_DEVICE", 
    "OTHER_VEHICLES_ARTEFACT_FIT", 
    "OTHER_VEHICLES_SHELL_FIT", 
    "PREMIUM_IGR_EXTRA_NAME", 
    "RADIO_MODULE_NAME", 
    "RENTALS_EXTRA_NAME", 
    "RESTORE_VEHICLE", 
    "SHELL", 
    "SHOP", 
    "SHOP_VEHICLES_FILTERS_VO_CLASS", 
    "SPG_FILTER_NAME", 
    "STORE", 
    "STORE_ACTIONS", 
    "TRADE_IN_VEHICLE", 
    "TURRET_MODULE_NAME", 
    "VEHICLE", 
    "VEHICLES_FILTERS_VO_CLASS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.SmallCardFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getExtras", 
    "_getHeaderData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.SmallCardFormatter._getExtras

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.SmallCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.SmallCardFormatter._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_formatters.SmallCardFormatter"
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters._ACTIONS_PRIORITY_LEVEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL_VISIBLE", 
    "PRIORITY_1", 
    "PRIORITY_2", 
    "PRIORITY_3", 
    "PRIORITY_4"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters._LAYOUT_TEMPLATE_FIELDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BTNLABEL", 
    "CARDS", 
    "COLUMNLEFT", 
    "COLUMNRIGHT", 
    "COMINGSOON", 
    "EMPTY", 
    "HEROCARD", 
    "INFO", 
    "TITLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters._VISIBLE_CARDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ACTIONS", 
    "ANNOUNCED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters._dumpLayoutSkeleton

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters._getNewActiveActionsCounter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventsCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters._ltf

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BTNLABEL", 
    "CARDS", 
    "COLUMNLEFT", 
    "COLUMNRIGHT", 
    "COMINGSOON", 
    "EMPTY", 
    "HEROCARD", 
    "INFO", 
    "TITLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters._pl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL_VISIBLE", 
    "PRIORITY_1", 
    "PRIORITY_2", 
    "PRIORITY_3", 
    "PRIORITY_4"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.getActionInfoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.getActiveActions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventsCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.getAllActionsInfoIterator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actions, entities)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.getAnnouncedActionInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (info)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.getNewActiveActions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventsCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.methodcaller

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

methodcaller(name, ...) --> methodcaller object

Return a callable object that calls the given method on its operand.
After f = methodcaller('name'), the call f(r) returns r.name().
After g = methodcaller('name', 'date', foo=1), the call g(r) returns
r.name('date', foo=1).

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_formatters.visitEventGUI

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder.createLayoutTemplate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder.markVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder.getSuitableFormatter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder.getAllVisibleDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionsBuilder._ActionsBuilder__setVisualPriority (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter._getTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter.format (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter._packGui (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter._getExtras (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters._ACTIONS_PRIORITY_LEVEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter._packGui (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter._getExtras (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.HeroCardFormatter._getDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ComingSoonCardFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ComingSoonCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ComingSoonCardFormatter._getExtras (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ComingSoonCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ComingSoonCardFormatter._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters._ltf - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ACTIONS_SIZE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.methodcaller - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters._pl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters._LAYOUT_TEMPLATE_FIELDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.SmallCardFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.SmallCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.SmallCardFormatter._getExtras (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.SmallCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.SmallCardFormatter._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters._VISIBLE_CARDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.NormalCardFormatter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionCardFormatter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.NormalCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.NormalCardFormatter._getExtras (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.NormalCardFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.NormalCardFormatter._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS.getActionDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer.add (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer._ActionComposer__composeCollections (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_formatters.ActionComposer.getActions (Runtime class dictionary)