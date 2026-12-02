# comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers
- **Objects:** 70
- **Updated:** 2026-12-02 10:58:36

## Objects

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/Scaleform/daapi/view/lobby/user_cm_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "IComp7LightController", 
    "MENU", 
    "PREBATTLE_ACTION_NAME", 
    "PrimeTimeStatus", 
    "USER", 
    "UserVehicleCMHandler", 
    "absolute_import", 
    "addComp7LightSquadInfo", 
    "createComp7LightSquad", 
    "dependency", 
    "findFirst", 
    "typing"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU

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

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

**Additional Topics:** Equipment and Consumables

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

**Additional Topics:** Missions and Objectives

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

**Additional Topics:** Vehicles

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PREBATTLE_ACTION_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "COMP7_LIGHT_SQUAD", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.PREBATTLE_ACTION_NAME", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PREBATTLE_ACTION_NAME._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PREBATTLE_ACTION_NAME"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PrimeTimeStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "AVAILABLE", 
    "FROZEN", 
    "NOT_AVAILABLE", 
    "NOT_SET"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "CREATE_COMP7_LIGHT_SQUAD"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.lobby_constants.USER"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "_manageVehCompareOptions", 
    "comparisonBasket", 
    "fini", 
    "onOptionSelect"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler"
  ]
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler._manageVehCompareOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler.onOptionSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler"
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.addComp7LightSquadInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.createComp7LightSquad

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cm)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.cst_item_ctx_menu (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterInfluenceLocale (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterBonusLocale (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_level (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.browser_customtitle (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.nations (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tank_params (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months_full (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.contextmenu (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tankmen (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.internetProviderTariff (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.denunciation (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.loading_battletypes_desc (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterDescriptionLocale (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_weekdays_short (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.classesShort (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.loading_battletypes (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.getNationTreeTitle (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.internetProviderName (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterTypeLocale (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.levels_roman (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.levels (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterLimitLocale (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_months_short (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.datetime_weekdays_full (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.moduleinfo_compatible (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_vehicletype (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.header_vehicletype_elite (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.MENU.boosterQualityLocale (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.USER - **INHERITS** -> gui.Scaleform.daapi.view.lobby.lobby_constants.USER (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.user_cm_handlers.AppealCMHandler (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler.fini (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler.onOptionSelect (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler._manageVehCompareOptions (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.UserVehicleCMHandler._generateOptions (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PREBATTLE_ACTION_NAME - **INHERITS** -> gui.prb_control.settings.PREBATTLE_ACTION_NAME (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PREBATTLE_ACTION_NAME - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PREBATTLE_ACTION_NAME - **DECLARES_METHOD** -> comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PREBATTLE_ACTION_NAME._const_type (Runtime class dictionary)
- comp7_light.gui.Scaleform.daapi.view.lobby.user_cm_handlers.PrimeTimeStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)