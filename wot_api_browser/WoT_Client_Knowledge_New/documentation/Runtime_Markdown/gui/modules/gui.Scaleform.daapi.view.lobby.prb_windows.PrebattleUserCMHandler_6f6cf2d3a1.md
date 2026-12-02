# gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler
- **Objects:** 76
- **Updated:** 2026-12-02 11:01:42

## Objects

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/prb_windows/PrebattleUserCMHandler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "AppealCMHandler", 
    "ILegacyListener", 
    "KICK_FROM_PREBATTLE", 
    "KickPlayerCtx", 
    "MENU", 
    "PROTO_TYPE", 
    "PrebattleUserCMHandler", 
    "USER", 
    "absolute_import", 
    "adisp_process", 
    "kickPlayerFromPrebattle", 
    "proto_getter", 
    "registerLobbyContexMenuHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_addAppealInfo", 
    "_addVehicleInfo", 
    "_clearFlashValues", 
    "_createSubMenuItem", 
    "_getSubmenuData", 
    "_initFlashValues", 
    "_isAppealsForTopicEnabled", 
    "denunciator", 
    "fini", 
    "vehicleCD"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._addAppealInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._addVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._clearFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._createSubMenuItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._getSubmenuData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._isAppealsForTopicEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, topic)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler.denunciator

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler.vehicleCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, actorInfo, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onPlayerTeamNumberChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, propertyName, propertyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.KICK_FROM_PREBATTLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

kickPlayerFromPrebattle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.KickPlayerCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_KickPlayerCtx__pID", 
    "getPlayerID", 
    "getRequestType"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.KickPlayerCtx.getPlayerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.KickPlayerCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.KickPlayerCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.KickPlayerCtx"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU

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

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PROTO_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BW", 
    "BW_CHAT2", 
    "MIGRATION", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_addMutedInfo", 
    "_addPrebattleInfo", 
    "_canKickPlayer", 
    "bwProto", 
    "fini", 
    "kickPlayerFromPrebattle", 
    "onPlayerRemoved"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler._addMutedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler._addPrebattleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options, userCMInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler._canKickPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler.kickPlayerFromPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler.onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.USER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ADD_TO_FRIENDS", 
    "ADD_TO_IGNORED", 
    "CLAN_INFO", 
    "COPY_TO_CLIPBOARD", 
    "CREATE_BATTLE_ROYALE_SQUAD", 
    "CREATE_EVENT_SQUAD", 
    "CREATE_MAPBOX_SQUAD", 
    "CREATE_PRIVATE_CHANNEL", 
    "CREATE_SQUAD", 
    "END_REFERRAL_COMPANY", 
    "INFO", 
    "INVITE", 
    "REMOVE_FROM_FRIENDS", 
    "REMOVE_FROM_IGNORED", 
    "REQUEST_FRIENDSHIP", 
    "SEND_CLAN_INVITE", 
    "SET_MUTED", 
    "UNSET_MUTED", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.kickPlayerFromPrebattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.proto_getter"
}

### gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.registerLobbyContexMenuHandler

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (optionID, commandHandler)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onRostersChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.BaseUserCMHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._clearFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._getSubmenuData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._addAppealInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._isAppealsForTopicEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler.vehicleCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler.denunciator (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._addVehicleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._createSubMenuItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.AppealCMHandler._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.USER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.proto_getter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.proto_getter.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.KickPlayerCtx - **INHERITS** -> gui.prb_control.entities.base.legacy.ctx.LegacyRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.KickPlayerCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.KickPlayerCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.KickPlayerCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.KickPlayerCtx.getPlayerID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler._addMutedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler._addPrebattleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler.kickPlayerFromPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler.onPlayerRemoved (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.prb_windows.PrebattleUserCMHandler.PrebattleUserCMHandler._canKickPlayer (Runtime class dictionary)