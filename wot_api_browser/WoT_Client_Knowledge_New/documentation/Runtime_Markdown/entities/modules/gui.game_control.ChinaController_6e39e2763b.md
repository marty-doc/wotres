# gui.game_control.ChinaController

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.ChinaController
- **Objects:** 72
- **Updated:** 2026-12-02 11:05:08

## Objects

### gui.game_control.ChinaController

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/ChinaController.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ChinaController", 
    "IBrowserController", 
    "IChinaController", 
    "IGameSessionController", 
    "MENU", 
    "NoChinaController", 
    "absolute_import", 
    "adisp_process", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.ChinaController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ChinaController__browserClosed", 
    "browser", 
    "gameSession", 
    "onDisconnected", 
    "showBrowser"
  ], 
  "bases": [
    "skeletons.gui.game_control.IChinaController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.ChinaController._ChinaController__browserClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.ChinaController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.ChinaController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.ChinaController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.ChinaController.showBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.ChinaController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IBrowserController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "addFilterHandler", 
    "delBrowser", 
    "getAllBrowsers", 
    "getBrowser", 
    "load", 
    "onBrowserAdded", 
    "onBrowserDeleted", 
    "removeFilterHandler"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IBrowserController.addFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ChinaController.IBrowserController.delBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IBrowserController.getAllBrowsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IBrowserController.getBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, browserID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IBrowserController.load

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IBrowserController.removeFilterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IBrowserController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.game_control.ChinaController.IChinaController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "showBrowser"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IChinaController.showBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IChinaController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.ChinaController.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.ChinaController.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.ChinaController.IGameSessionController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU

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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ChinaController.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ChinaController.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ChinaController.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ChinaController.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ChinaController.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ChinaController.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ChinaController.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.ChinaController.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.ChinaController.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.game_control.ChinaController.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.ChinaController.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.ChinaController.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.ChinaController.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.ChinaController.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Hangar and Garage

### gui.game_control.ChinaController.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.MENU"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.ChinaController.NoChinaController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "showBrowser"
  ], 
  "bases": [
    "skeletons.gui.game_control.IChinaController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.NoChinaController.showBrowser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.ChinaController.NoChinaController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.ChinaController.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

## Relationships

- gui.game_control.ChinaController.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.ChinaController.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.ChinaController.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.ChinaController.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.ChinaController.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.ChinaController.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.ChinaController.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.ChinaController.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.ChinaController.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.ChinaController.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.ChinaController.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.game_control.ChinaController.IGameSessionController - **DECLARES_PROPERTY** -> gui.game_control.ChinaController.IGameSessionController.isAdult (Runtime property descriptor)
- gui.game_control.ChinaController.IChinaController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.ChinaController.IChinaController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IChinaController.showBrowser (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.header_level (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.browser_customtitle (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.nations (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.tank_params (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.datetime_months_full (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.contextmenu (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.tankmen (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.internetProviderTariff (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.denunciation (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.datetime_months (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.classesShort (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.loading_battletypes (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.internetProviderName (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.levels_roman (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.levels (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.datetime_months_short (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.header_vehicletype (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.game_control.ChinaController.MENU - **DECLARES_METHOD** -> gui.game_control.ChinaController.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.game_control.ChinaController.NoChinaController - **INHERITS** -> skeletons.gui.game_control.IChinaController (Runtime class __bases__)
- gui.game_control.ChinaController.NoChinaController - **DECLARES_METHOD** -> gui.game_control.ChinaController.NoChinaController.showBrowser (Runtime class dictionary)
- gui.game_control.ChinaController - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.ChinaController.IBrowserController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.ChinaController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IBrowserController.load (Runtime class dictionary)
- gui.game_control.ChinaController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IBrowserController.getAllBrowsers (Runtime class dictionary)
- gui.game_control.ChinaController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IBrowserController.removeFilterHandler (Runtime class dictionary)
- gui.game_control.ChinaController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IBrowserController.addFilterHandler (Runtime class dictionary)
- gui.game_control.ChinaController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IBrowserController.getBrowser (Runtime class dictionary)
- gui.game_control.ChinaController.IBrowserController - **DECLARES_METHOD** -> gui.game_control.ChinaController.IBrowserController.delBrowser (Runtime class dictionary)
- gui.game_control.ChinaController.ChinaController - **INHERITS** -> skeletons.gui.game_control.IChinaController (Runtime class __bases__)
- gui.game_control.ChinaController.ChinaController - **DECLARES_METHOD** -> gui.game_control.ChinaController.ChinaController.onDisconnected (Runtime class dictionary)
- gui.game_control.ChinaController.ChinaController - **DECLARES_METHOD** -> gui.game_control.ChinaController.ChinaController.showBrowser (Runtime class dictionary)
- gui.game_control.ChinaController.ChinaController - **DECLARES_METHOD** -> gui.game_control.ChinaController.ChinaController._ChinaController__browserClosed (Runtime class dictionary)