# gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp
- **Objects:** 231
- **Updated:** 2026-12-02 11:02:37

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/vehicle_preview_dp.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "CompensationType", 
    "Currency", 
    "DefaultVehPreviewDataProvider", 
    "GUI_NATIONS_ORDER_INDEX_REVERSED", 
    "IItemsCache", 
    "IVehPreviewDataProvider", 
    "ItemPackTypeGroup", 
    "MENU", 
    "MONEY_UNDEFINED", 
    "Money", 
    "R", 
    "RES_ICONS", 
    "STORE_CONSTANTS", 
    "TOOLTIPS_CONSTANTS", 
    "Vehicle", 
    "_CUSTOM_OFFER_ACTION_PERCENT", 
    "_createOfferVO", 
    "_createVehicleVO", 
    "_getRentTooltipData", 
    "_logger", 
    "_ms", 
    "_vehicleComparisonKey", 
    "absolute_import", 
    "backport", 
    "collapseItemsPack", 
    "dependency", 
    "factory", 
    "getBWFormatter", 
    "getCompensateItemsCount", 
    "getCouponBonusesForItemPack", 
    "getCouponDiscountForItemPack", 
    "getDataMultiVehicles", 
    "getDataOneVehicle", 
    "getStyle", 
    "getTillTimeString", 
    "icons", 
    "int2roman", 
    "logging", 
    "makeHtmlString", 
    "makeTooltip", 
    "moneyWithIcon", 
    "nations", 
    "text_styles", 
    "typing", 
    "vehicle_collector_helper"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.CompensationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "MONEY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_DefaultVehPreviewDataProvider__getCompensationData", 
    "_DefaultVehPreviewDataProvider__getCustomOfferData", 
    "_DefaultVehPreviewDataProvider__getWarningInfo", 
    "_DefaultVehPreviewDataProvider__itemsCache", 
    "_DefaultVehPreviewDataProvider__packCompensation", 
    "getBuyType", 
    "getBuyingPanelData", 
    "getItemPackBuyingPanelData", 
    "getItemsPackData", 
    "getOffersBuyingPanelData", 
    "getOffersData", 
    "packCouponData", 
    "separateItemsPack"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getCompensationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsPack)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getCustomOfferData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getWarningInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (data, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__packCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getBuyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getBuyingPanelData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getItemPackBuyingPanelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, itemsPack, couponSelected, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getItemsPackData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, items, vehicleItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getOffersBuyingPanelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getOffersData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offers, activeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.packCouponData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemsPack, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.separateItemsPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (packItems)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getBuyType", 
    "getBuyingPanelData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider.getBuyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider.getBuyingPanelData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.ItemPackTypeGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "ALL", 
    "UNDEFINED", 
    "WEIGHT", 
    "_Money__convert", 
    "_Money__getCurrenciesIterator", 
    "_copy", 
    "_setValue", 
    "_values", 
    "apply", 
    "bpcoin", 
    "copy", 
    "credits", 
    "crystal", 
    "currencies", 
    "equipCoin", 
    "eventCoin", 
    "exchange", 
    "exchange_rates_with_discount_provider", 
    "extractMoneyDict", 
    "get", 
    "getCurrency", 
    "getNegative", 
    "getPositive", 
    "getSetCurrencies", 
    "getShortage", 
    "getSignValue", 
    "gold", 
    "hasMoney", 
    "isCompound", 
    "isCurrencyDefined", 
    "isDefined", 
    "isSet", 
    "items", 
    "iterallitems", 
    "iteritems", 
    "makeFrom", 
    "makeFromMoneyTuple", 
    "makeMoney", 
    "replace", 
    "replaceAll", 
    "toAbs", 
    "toDict", 
    "toDictsList", 
    "toMoneyTuple", 
    "toNonNegative", 
    "toSignDict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.R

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.STORE_CONSTANTS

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._CUSTOM_OFFER_ACTION_PERCENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._createOfferVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._createVehicleVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawItem, itemsCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._getRentTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (offer)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp._vehicleComparisonKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.collapseItemsPack

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getBWFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getCompensateItemsCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawItem, itemsCache)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getCouponBonusesForItemPack

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemsPack)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getCouponDiscountForItemPack

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getDataMultiVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemsPack, vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getDataOneVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemsPack, vehicle, vehicleGroupId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getStyle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currency)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.getTillTimeString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.moneyWithIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.CompensationType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp - **IMPORTS** -> gui.shared.gui_items.Vehicle (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider.getBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider.getBuyType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.ItemPackTypeGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp - **IMPORTS** -> gui.shared.utils.vehicle_collector_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.IVehPreviewDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.packCouponData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__packCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getBuyType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getOffersData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getCustomOfferData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getItemPackBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.separateItemsPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getItemsPackData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getCompensationData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider._DefaultVehPreviewDataProvider__getWarningInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.DefaultVehPreviewDataProvider.getOffersBuyingPanelData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp.STORE_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.vehicle_preview_dp - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)