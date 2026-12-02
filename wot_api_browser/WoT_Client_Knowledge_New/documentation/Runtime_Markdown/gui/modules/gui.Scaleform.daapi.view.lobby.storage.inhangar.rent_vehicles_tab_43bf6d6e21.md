# gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab
- **Objects:** 225
- **Updated:** 2026-12-02 11:02:01

## Objects

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/inhangar/rent_vehicles_tab.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "CONTEXT_MENU_HANDLER_TYPE", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IRentalsController", 
    "MENU", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RentLeftFormatter", 
    "RentVehiclesTabView", 
    "RentVehiclesTabViewMeta", 
    "StorageCarouselDataProvider", 
    "StorageCarouselFilter", 
    "_RentStorageCarouselFilter", 
    "_RentVehiclesDataProvider", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "shared_events"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.CONTEXT_MENU_HANDLER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 64, 
  "attribute_names": [
    "BASE_CLAN", 
    "BASE_USER", 
    "BATTLE_RESULTS_USER", 
    "BATTLE_ROYALE_VEHICLE", 
    "BLUEPRINT_VEHICLE", 
    "BR_BATTLE_RESULT_CONTEXT_MENU", 
    "CHANNEL_LIST", 
    "COMP_LEADERBOARD_USER", 
    "CONTACTS_GROUP", 
    "CREW_MEMBER", 
    "CREW_TANKMAN", 
    "CUSTOMIZATION_ITEM", 
    "CUSTOM_USER", 
    "FORT_BUILDING", 
    "PLAYER_CONTACTS", 
    "POST_PROGRESSION_VEHICLE", 
    "PREBATTLE_USER", 
    "PROFILE_VEHICLE", 
    "QT_CREW_MEMBER", 
    "RESEARCH_ITEM", 
    "RESEARCH_VEHICLE", 
    "SHOP", 
    "STORAGE_BLUEPRINTS_ITEM", 
    "STORAGE_BONS_ITEM", 
    "STORAGE_CREW_BOOKS_ITEM", 
    "STORAGE_CREW_BOOKS_NO_SALE_ITEM", 
    "STORAGE_CUSTOMZIZATION_ITEM", 
    "STORAGE_DEMOUNT_KIT_ITEM", 
    "STORAGE_EQUIPMENT_ITEM", 
    "STORAGE_FOR_SELL_ITEM", 
    "STORAGE_MENTORING_LICENSE_ITEM", 
    "STORAGE_MODULES_SHELLS_ITEM", 
    "STORAGE_OPTIONAL_DEVICE_ITEM", 
    "STORAGE_OPTIONAL_MODERNIZED_DEVICE_ITEM", 
    "STORAGE_RECERTIFICATION_FORM_ITEM", 
    "STORAGE_VEHICLES_REGULAR_ITEM", 
    "STORAGE_VEHICLES_RENTED_ITEM", 
    "STORAGE_VEHICLES_RESTORE_ITEM", 
    "STORE_VEHICLE", 
    "STRONGHOLD_USER", 
    "TANK_SETUP_BATTLE_ABILITY_ITEM", 
    "TANK_SETUP_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_BATTLE_BOOSTER_ITEM", 
    "TANK_SETUP_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_CONSUMABLE_ITEM", 
    "TANK_SETUP_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_ABILITY_SLOT", 
    "TANK_SETUP_HANGAR_BATTLE_BOOSTER_SLOT", 
    "TANK_SETUP_HANGAR_CONSUMABLE_SLOT", 
    "TANK_SETUP_HANGAR_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_HANGAR_SHELL_SLOT", 
    "TANK_SETUP_MODULE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_ITEM", 
    "TANK_SETUP_OPTIONAL_DEVICE_SLOT", 
    "TANK_SETUP_SHELL_ITEM", 
    "TANK_SETUP_SHELL_SLOT", 
    "TECHNICAL_MAINTENANCE", 
    "UNIT_USER", 
    "VEHICLE", 
    "VEH_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "filterRentPackages", 
    "getRentPackagesInfo", 
    "getRentPriceOfPackage", 
    "onRentChangeNotify"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController.filterRentPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController.getRentPackagesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices, currentRentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController.getRentPriceOfPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, rentType, packageID, package)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter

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

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentBattlesLeftStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentLeftStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentRankedSeasonLeftStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentData, timeStyle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentSeasonLeftStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentTimeLeftStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentWinsLeftStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getUntilTimeLeftStr

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_RentVehiclesTabView__onCacheResync", 
    "_RentVehiclesTabView__updateVehicles", 
    "_buildItems", 
    "_createDataProvider", 
    "_dispose", 
    "_getItemTypeID", 
    "_getVO", 
    "_itemsCache", 
    "_populate", 
    "_rentalsCtrl", 
    "removeItem", 
    "showItemInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.RentVehiclesTabViewMeta.RentVehiclesTabViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._RentVehiclesTabView__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._RentVehiclesTabView__updateVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._buildItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._createDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView.showItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "removeItem"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabViewMeta.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_buildVehicle", 
    "_getVehicleStats", 
    "_setBaseCriteria", 
    "_vehicleComparisonKey"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._getVehicleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._setBaseCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._vehicleComparisonKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "load"
  ], 
  "bases": [
    "gui.filters.carousel_filter.SessionCarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselFilter.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentStorageCarouselFilter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "save"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter"
  ]
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentStorageCarouselFilter.save

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentStorageCarouselFilter"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_addCriteria", 
    "_buildVehicle", 
    "applyFilter"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider._addCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider._buildVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider.applyFilter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView - **INHERITS** -> gui.Scaleform.daapi.view.meta.RentVehiclesTabViewMeta.RentVehiclesTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._buildItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView.removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView.showItemInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._getItemTypeID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._RentVehiclesTabView__updateVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._createDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabView._RentVehiclesTabView__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.CONTEXT_MENU_HANDLER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentStorageCarouselFilter - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentStorageCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentStorageCarouselFilter.save (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.common.vehicle_carousel.carousel_data_provider.CarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._getVehicleStats (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._vehicleComparisonKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._setBaseCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentWinsLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentRankedSeasonLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentTimeLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getUntilTimeLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentSeasonLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentLeftFormatter.getRentBattlesLeftStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselFilter - **INHERITS** -> gui.filters.carousel_filter.SessionCarouselFilter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselFilter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.StorageCarouselFilter.load (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.category_view.InventoryCategoryView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.RentVehiclesTabViewMeta.removeItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.StorageCarouselDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider.applyFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider._buildVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab._RentVehiclesDataProvider._addCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.inhangar.rent_vehicles_tab.IItemsCache.onDisconnected (Runtime class dictionary)