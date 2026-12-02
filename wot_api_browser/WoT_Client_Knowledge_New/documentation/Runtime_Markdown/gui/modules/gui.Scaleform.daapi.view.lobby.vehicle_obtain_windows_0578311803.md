# gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows
- **Objects:** 343
- **Updated:** 2026-12-02 11:02:28

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_obtain_windows.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "ACTION_TOOLTIPS_TYPE", 
    "CONST_CONTAINER", 
    "Currency", 
    "DIALOGS", 
    "DIALOG_BUTTON_ID", 
    "GUI_ITEM_TYPE", 
    "I18nConfirmDialogMeta", 
    "IItemsCache", 
    "ILobbyContext", 
    "IRentalsController", 
    "IRestoreController", 
    "ITEM_PRICE_EMPTY", 
    "ITradeInController", 
    "ItemPrice", 
    "LOG_ERROR", 
    "MENU", 
    "Money", 
    "SYSTEM_MESSAGES", 
    "SoftException", 
    "SystemMessages", 
    "TOOLTIPS", 
    "VEHICLE_BUY_WINDOW_ALIASES", 
    "VehicleBuyEvent", 
    "VehicleBuyWindow", 
    "VehicleBuyWindowMeta", 
    "VehicleBuyWindowState", 
    "VehicleBuyer", 
    "VehicleRenter", 
    "VehicleRestoreProcessor", 
    "VehicleRestoreWindow", 
    "VehicleSlotBuyer", 
    "VehicleTradeInProcessor", 
    "_TABS", 
    "absolute_import", 
    "constants", 
    "decorators", 
    "dependency", 
    "g_clientUpdateManager", 
    "i18n", 
    "isWithinMaxRentTime", 
    "makeTooltip", 
    "makeVehicleVO", 
    "moneyWithIcon", 
    "namedtuple", 
    "neutral", 
    "packActionTooltipData", 
    "packItemActionTooltipData", 
    "packItemRentActionTooltipData", 
    "parseRentID", 
    "showBuyGoldForVehicleWebOverlay", 
    "showI18nConfirmDialog", 
    "showVehicleReceivedResultMessages", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ACTION_TOOLTIPS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "AMMO", 
    "BOOSTER", 
    "CAMOUFLAGE", 
    "ECONOMICS", 
    "EMBLEMS", 
    "ITEM", 
    "RENT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency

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

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.DIALOGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1126, 
  "attribute_names": [
    "ACCOUNTCOMPLETION_ACCOUNTALREADYHASEMAIL", 
    "ACCOUNTCOMPLETION_ACTIVATE_BUTTON", 
    "ACCOUNTCOMPLETION_ACTIVATE_COUNTDOWNTEXT", 
    "ACCOUNTCOMPLETION_ACTIVATE_ENTERCREDENTIALSAGAIN", 
    "ACCOUNTCOMPLETION_ACTIVATE_KEYDIED", 
    "ACCOUNTCOMPLETION_ACTIVATE_KEYERROR", 
    "ACCOUNTCOMPLETION_ACTIVATE_MISSPELL", 
    "ACCOUNTCOMPLETION_ACTIVATE_TEXT", 
    "ACCOUNTCOMPLETION_ACTIVATE_TITLE", 
    "ACCOUNTCOMPLETION_ACTIVATE_TOOMANYINCORRECTTRIES", 
    "ACCOUNTCOMPLETION_ADD", 
    "ACCOUNTCOMPLETION_ALREADYLINKED_SUBTITLE", 
    "ACCOUNTCOMPLETION_ALREADYLINKED_TITLE", 
    "ACCOUNTCOMPLETION_CANCEL", 
    "ACCOUNTCOMPLETION_EMAILALREADYTAKEN", 
    "ACCOUNTCOMPLETION_EMAILFORBIDDEN", 
    "ACCOUNTCOMPLETION_EMAILISTOOLONG", 
    "ACCOUNTCOMPLETION_EMAILISTOOSHORT", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ALREADYCONFIRMED_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ALREADYCONFIRMED_TITLE", 
    "ACCOUNTCOMPLETION_EMAILOVERLAY_ERROR_CODEALREADYSENT", 
    "ACCOUNTCOMPLETION_EMAILPROVIDERBANNED", 
    "ACCOUNTCOMPLETION_EMAILRESTRICTEDBYCOUNTRY", 
    "ACCOUNTCOMPLETION_EMAILRESTRICTEDBYCOUNTRYHEADER", 
    "ACCOUNTCOMPLETION_EMAIL_FIELDNAME", 
    "ACCOUNTCOMPLETION_EMAIL_FIELDPLACEHOLDER", 
    "ACCOUNTCOMPLETION_EMAIL_FULLACCESS_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAIL_FULLACCESS_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_SUBTITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLE", 
    "ACCOUNTCOMPLETION_ERRORISWRONG", 
    "ACCOUNTCOMPLETION_LATER", 
    "ACCOUNTCOMPLETION_REWARDSTITLE", 
    "ACCOUNTCOMPLETION_SUBMIT", 
    "ACCOUNTCOMPLETION_WAITING_QUEUE", 
    "ACCOUNTCOMPLETION_WARNINGSERVERUNAVAILABLE", 
    "ACCOUNTCOMPLETION_WARNINGSERVERUNAVAILABLETIMED", 
    "ALL_ENUM", 
    "BARRACKSEXPANDNOTENOUGHMONEY_CANCEL", 
    "BARRACKSEXPANDNOTENOUGHMONEY_MESSAGE", 
    "BARRACKSEXPANDNOTENOUGHMONEY_SUBMIT", 
    "BARRACKSEXPANDNOTENOUGHMONEY_TITLE", 
    "BARRACKSEXPAND_CANCEL", 
    "BARRACKSEXPAND_MESSAGE", 
    "BARRACKSEXPAND_SUBMIT", 
    "BARRACKSEXPAND_TITLE", 
    "BATTLEROYALE_PREBATTLE_CANCEL", 
    "BATTLEROYALE_PREBATTLE_MESSAGE", 
    "BATTLEROYALE_PREBATTLE_SUBMIT", 
    "BATTLEROYALE_PREBATTLE_TITLE", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_CANCEL", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_MESSAGE", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_SUBMIT", 
    "BOOSTERSWINDOW_ACTIVATIONCONFIRMATION_TITLE", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_CANCEL", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_MESSAGE", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_SUBMIT", 
    "BOOSTERSWINDOW_REPLACECONFIRMATION_TITLE", 
    "BUYCONFIRMATION_CANCEL", 
    "BUYCONFIRMATION_MESSAGE", 
    "BUYCONFIRMATION_MESSAGECOMBINE", 
    "BUYCONFIRMATION_STRINGEQUIPMENT_SUBMIT", 
    "BUYCONFIRMATION_SUBMIT", 
    "BUYCONFIRMATION_TITLE", 
    "BUYINSTALLCONFIRMATION_CANCEL", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_HIGHLIGHTENTEXT", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_POSTFIX", 
    "BUYINSTALLCONFIRMATION_CONFLICTEDMESSAGE_PREFIX", 
    "BUYINSTALLCONFIRMATION_MESSAGE", 
    "BUYINSTALLCONFIRMATION_MESSAGECOMBINE", 
    "BUYINSTALLCONFIRMATION_SUBMIT", 
    "BUYINSTALLCONFIRMATION_TITLE", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_CANCEL", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_MESSAGE", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_SUBMIT", 
    "BUYPREMWITHOUTBENEFITSCONFIRMATION_TITLE", 
    "BUYSLOTCONFIRMATION_CANCEL", 
    "BUYSLOTCONFIRMATION_MESSAGE", 
    "BUYSLOTCONFIRMATION_SUBMIT", 
    "BUYSLOTCONFIRMATION_TITLE", 
    "BUYSLOTNOTENOUGH_CREDITS_CANCEL", 
    "BUYSLOTNOTENOUGH_CREDITS_MESSAGE", 
    "BUYSLOTNOTENOUGH_CREDITS_SUBMIT", 
    "BUYSLOTNOTENOUGH_CREDITS_TITLE", 
    "BUYSLOTNOTENOUGH_GOLD_CANCEL", 
    "BUYSLOTNOTENOUGH_GOLD_MESSAGE", 
    "BUYSLOTNOTENOUGH_GOLD_SUBMIT", 
    "BUYSLOTNOTENOUGH_GOLD_TITLE", 
    "BUYSLOTSHOPCONFIRMATION_CANCEL", 
    "BUYSLOTSHOPCONFIRMATION_MESSAGECOMBINE", 
    "BUYSLOTSHOPCONFIRMATION_SUBMIT", 
    "BUYSLOTSHOPCONFIRMATION_TITLE", 
    "BUYSLOT_HANGARSLOT_HEADER", 
    "BUYVEHICLEWINDOW_AMMOCHECKBOX", 
    "BUYVEHICLEWINDOW_CANCELBTN", 
    "BUYVEHICLEWINDOW_CREWINVEHICLE", 
    "BUYVEHICLEWINDOW_FREERENTSLOT", 
    "BUYVEHICLEWINDOW_FULLAMMO", 
    "BUYVEHICLEWINDOW_NOTEMPTYAMMO", 
    "BUYVEHICLEWINDOW_PRICELABEL", 
    "BUYVEHICLEWINDOW_SLOTCHECKBOX", 
    "BUYVEHICLEWINDOW_SUBMITBTN", 
    "BUYVEHICLEWINDOW_TABS_BUY", 
    "BUYVEHICLEWINDOW_TABS_TRADE", 
    "BUYVEHICLEWINDOW_TANKMENCHECKBOX", 
    "BUYVEHICLEWINDOW_TANKMENLABEL", 
    "BUYVEHICLEWINDOW_TANKMENTOTALLABEL", 
    "BUYVEHICLEWINDOW_TITLE", 
    "BUYVEHICLEWINDOW_TOTALLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_CANCELBTN", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_ERRORMESSAGE", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_QUESTION", 
    "BUYVEHICLEWINDOW_TRADEIN_CONFIRMATION_TITLE", 
    "BUYVEHICLEWINDOW_TRADEIN_INFO_NOVEHICLES", 
    "BUYVEHICLEWINDOW_TRADEIN_INFO_SAVING", 
    "BUYVEHICLEWINDOW_TRADEIN_PRICELABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_STUDYLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_SUBMITBTN", 
    "BUYVEHICLEWINDOW_TRADEIN_TANKMENCHECKBOX", 
    "BUYVEHICLEWINDOW_TRADEIN_TITLE", 
    "BUYVEHICLEWINDOW_TRADEIN_TOTALLABEL", 
    "BUYVEHICLEWINDOW_TRADEIN_VEHICLE_CHOOSE", 
    "BUYVEHICLEWINDOW_TRADEIN_WARNING", 
    "BUYVEHICLEWINDOW_TRADEIN_WARNING_CHOOSE", 
    "BUYVEHICLEWINDOW_WARNING", 
    "CHALLENGE_MISSIONS_ACTIVATION_CANCEL", 
    "CHALLENGE_MISSIONS_ACTIVATION_CONFIRM", 
    "CHALLENGE_MISSIONS_ACTIVATION_DESCRIPTION", 
    "CHALLENGE_MISSIONS_ACTIVATION_TITLE", 
    "CHALLENGE_MISSIONS_RESTART_CANCEL", 
    "CHALLENGE_MISSIONS_RESTART_CONFIRM", 
    "CHALLENGE_MISSIONS_RESTART_DESCRIPTION", 
    "CHALLENGE_MISSIONS_RESTART_FREE_TITLE", 
    "CHALLENGE_MISSIONS_RESTART_PAID_TITLE", 
    "CHALLENGE_MISSIONS_SURRENDER_CANCEL", 
    "CHALLENGE_MISSIONS_SURRENDER_CONFIRM", 
    "CHALLENGE_MISSIONS_SURRENDER_DESCRIPTION", 
    "CHALLENGE_MISSIONS_SURRENDER_TITLE", 
    "CHANGEGRAPHICS_CANCEL", 
    "CHANGEGRAPHICS_MESSAGE", 
    "CHANGEGRAPHICS_SUBMIT", 
    "CHANGEGRAPHICS_TITLE", 
    "CHANGEPERIPHERYANDREMEMBER_CANCEL", 
    "CHANGEPERIPHERYANDREMEMBER_MESSAGE", 
    "CHANGEPERIPHERYANDREMEMBER_SUBMIT", 
    "CHANGEPERIPHERYANDREMEMBER_TITLE", 
    "CHANGEPERIPHERY_CANCEL", 
    "CHANGEPERIPHERY_MESSAGE", 
    "CHANGEPERIPHERY_SUBMIT", 
    "CHANGEPERIPHERY_TITLE", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_CANCEL", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_MESSAGE", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_SUBMIT", 
    "CHANGEROAMINGPERIPHERYANDREMEMBER_TITLE", 
    "CHANGEROAMINGPERIPHERY_CANCEL", 
    "CHANGEROAMINGPERIPHERY_MESSAGE", 
    "CHANGEROAMINGPERIPHERY_SUBMIT", 
    "CHANGEROAMINGPERIPHERY_TITLE", 
    "CLANCONFIRMJOINING_CANCEL", 
    "CLANCONFIRMJOINING_MESSAGE", 
    "CLANCONFIRMJOINING_MESSAGE_CLANEXIT", 
    "CLANCONFIRMJOINING_MESSAGE_CLANNAME", 
    "CLANCONFIRMJOINING_SUBMIT", 
    "CLANCONFIRMJOINING_TITLE", 
    "CLAN_DATA_NOT_AVAILABLE_CANCEL", 
    "CLAN_DATA_NOT_AVAILABLE_MESSAGE", 
    "CLAN_DATA_NOT_AVAILABLE_TITLE", 
    "COMMON_CANCEL", 
    "COMMON_CONFIRM_CANCEL", 
    "COMMON_CONFIRM_SUBMIT", 
    "COMMON_COST", 
    "COMMON_ERROR_CANCEL", 
    "COMMON_SUBMIT", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_CANCEL", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_SUBMIT", 
    "CONFIRMBATTLEBOOSTERBUYANDINSTALL_TITLE", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_CANCEL", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_MESSAGE", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_SUBMIT", 
    "CONFIRMBATTLEBOOSTERINSTALLNOTSUITABLE_TITLE", 
    "CONFIRMBATTLEBOOSTERINSTALL_CANCEL", 
    "CONFIRMBATTLEBOOSTERINSTALL_MESSAGE", 
    "CONFIRMBATTLEBOOSTERINSTALL_SUBMIT", 
    "CONFIRMBATTLEBOOSTERINSTALL_TITLE", 
    "CONFIRMBUYANDINSTALL_CANCEL", 
    "CONFIRMBUYANDINSTALL_DEPOTMESSAGE", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDSTOOLTIP_AMOUNT", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDSTOOLTIP_BODY", 
    "CONFIRMBUYANDINSTALL_INSUFFICIENTFUNDSTOOLTIP_HEADER", 
    "CONFIRMBUYANDINSTALL_MESSAGE", 
    "CONFIRMBUYANDINSTALL_SELLMESSAGE", 
    "CONFIRMBUYANDINSTALL_SOLDMODULEINFO_COMPATIBLETANKS", 
    "CONFIRMBUYANDINSTALL_SOLDMODULEINFO_DESCRIPTION", 
    "CONFIRMBUYANDINSTALL_SUBMIT", 
    "CONFIRMBUYANDINSTALL_TITLE", 
    "CONFIRMBUY_TITLE", 
    "CONFIRMEQUIPMENTBUYINSTALL_SUBMIT", 
    "CONFIRMEQUIPMENTINSTALL_SUBMIT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_CANCEL", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_EXCHANGENONEEDTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_GOLDNOTENOUGHTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_NEEDGOLDTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_NEEDITEMSSTEPPERTITLE", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_NEEDITEMSTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_SUBMIT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGECREDITS_TITLE", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_CANCEL", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_EXCHANGENONEEDTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_GOLDNOTENOUGHTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_NEEDGOLDTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_NEEDITEMSSTEPPERTITLE", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_NEEDITEMSTEXT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_SUBMIT", 
    "CONFIRMEXCHANGEDIALOG_EXCHANGEXP_TITLE", 
    "CONFIRMEXCHANGEDIALOG_GOLDITEMSSTEPPERTITLE", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_CANCEL", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_EXCHANGENONEEDTEXT", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_GOLDNOTENOUGHTEXT", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_NEEDGOLDTEXT", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_NEEDITEMSSTEPPERTITLE", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_NEEDITEMSTEXT", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_SUBMIT", 
    "CONFIRMEXCHANGEDIALOG_RESTOREEXCHANGECREDITS_TITLE", 
    "CONFIRMMODULEDIALOG_COUNTLABEL", 
    "CONFIRMMODULEDIALOG_COUNTLABEL1", 
    "CONFIRMMODULEDIALOG_INVENTORY_TOTALLABEL1", 
    "CONFIRMMODULEDIALOG_PRICELABEL", 
    "CONFIRMMODULEDIALOG_PRICELABEL1", 
    "CONFIRMMODULEDIALOG_REZULTLABEL1", 
    "CONFIRMMODULEDIALOG_SHOP_TOTALLABEL1", 
    "CONFIRMMODULEDIALOG_TOTALLABEL", 
    "CONFIRMUNLOCK_CANCEL", 
    "CONFIRMUNLOCK_CONTENT_CURRENCYBLOCK_TEXT", 
    "CONFIRMUNLOCK_CONTENT_RESEARCHITEM_TEXT", 
    "CONFIRMUNLOCK_ITEM_MESSAGE", 
    "CONFIRMUNLOCK_SUBMIT", 
    "CONFIRMUNLOCK_TITLE", 
    "CONFIRMUNLOCK_VEHICLE_MESSAGE", 
    "CONTROLSWRONGNOTIFICATION", 
    "CONTROLSWRONGNOTIFICATIONSOUNDMODEINVALID_CANCEL", 
    "CONTROLSWRONGNOTIFICATIONSOUNDMODEINVALID_MESSAGE", 
    "CONTROLSWRONGNOTIFICATIONSOUNDMODEINVALID_SUBMIT", 
    "CONTROLSWRONGNOTIFICATIONSOUNDMODEINVALID_TITLE", 
    "CONTROLSWRONGNOTIFICATION_CANCEL", 
    "CONTROLSWRONGNOTIFICATION_MESSAGE", 
    "CONTROLSWRONGNOTIFICATION_SUBMIT", 
    "CONTROLSWRONGNOTIFICATION_TITLE", 
    "CREATEORDERCONFIRMATION_CANCEL", 
    "CREATEORDERCONFIRMATION_SUBMIT", 
    "CREATEORDERCONFIRMATION_TITLE", 
    "CREWBOOKPURCHASE_BTNDISABLEDTOOLTIP", 
    "CREWBOOKPURCHASE_DESCRIPTION_CREW", 
    "CREWBOOKPURCHASE_DESCRIPTION_PERSONAL", 
    "CREWBOOKPURCHASE_PURCHASE", 
    "CREWBOOKPURCHASE_PURCHASE_TITLE", 
    "CUSTOMIZATIONCONFIRMSELL_MESSAGE", 
    "CUSTOMIZATIONCONFIRMSELL_TITLE", 
    "CUSTOMIZATION_APPLYPROJECTIONDECALTOOTHERSEASONS_CANCEL", 
    "CUSTOMIZATION_APPLYPROJECTIONDECALTOOTHERSEASONS_MESSAGE", 
    "CUSTOMIZATION_APPLYPROJECTIONDECALTOOTHERSEASONS_SUBMIT", 
    "CUSTOMIZATION_APPLYPROJECTIONDECALTOOTHERSEASONS_THESE", 
    "CUSTOMIZATION_APPLYPROJECTIONDECALTOOTHERSEASONS_THIS", 
    "CUSTOMIZATION_APPLYPROJECTIONDECALTOOTHERSEASONS_TITLE", 
    "CUSTOMIZATION_BUY_INSTALL_BOUND_MESSAGE", 
    "CUSTOMIZATION_BUY_INSTALL_BOUND_TITLE", 
    "CUSTOMIZATION_CHANGE_INSTALL_BOUND_MESSAGE", 
    "CUSTOMIZATION_CHANGE_INSTALL_BOUND_TITLE", 
    "CUSTOMIZATION_CLOSE_CANCEL", 
    "CUSTOMIZATION_CLOSE_SUBMIT", 
    "CUSTOMIZATION_CLOSE_TITLE", 
    "CUSTOMIZATION_EXITTOSHOP_CANCEL", 
    "CUSTOMIZATION_EXITTOSHOP_SUBMIT", 
    "CUSTOMIZATION_EXITTOSHOP_TITLE", 
    "CUSTOMIZATION_FILTER_CANCEL", 
    "CUSTOMIZATION_FILTER_MESSAGE", 
    "CUSTOMIZATION_FILTER_SUBMIT", 
    "CUSTOMIZATION_FILTER_TITLE", 
    "CUSTOMIZATION_INSTALL_BOUND_CANCEL", 
    "CUSTOMIZATION_INSTALL_BOUND_SUBMIT", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_CANCEL", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_LAST_CANCEL", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_LAST_MESSAGE", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_LAST_SUBMIT", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_LAST_TITLE", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_MESSAGE", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_SUBMIT", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_PERMANENT_TITLE", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_TEMPORARY_CANCEL", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_TEMPORARY_MESSAGE", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_TEMPORARY_SUBMIT", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_TEMPORARY_TITLE", 
    "CUSTOMIZATION_INSTALL_INVOICE_ITEM_WILL_BE_DELETED", 
    "CUSTOMIZATION_REMOVE_ELEMENT_CANCEL", 
    "CUSTOMIZATION_REMOVE_ELEMENT_MESSAGE", 
    "CUSTOMIZATION_REMOVE_ELEMENT_SUBMIT", 
    "CUSTOMIZATION_REMOVE_ELEMENT_TITLE", 
    "DAILYQUESTS_DIALOGCONFIRMREROLL_TIMELIMITMSGDAYS", 
    "DAILYQUESTS_DIALOGCONFIRMREROLL_TIMELIMITMSGDAYSHOURS", 
    "DAILYQUESTS_DIALOGCONFIRMREROLL_TIMELIMITMSGHOURS", 
    "DAILYQUESTS_DIALOGCONFIRMREROLL_TIMELIMITMSGHOURSMINS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.DIALOGS.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.DIALOGS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.DIALOGS.vehicleselldialog_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.DIALOGS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.DIALOG_BUTTON_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CLOSE", 
    "HYPERLINK", 
    "SUBMIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.I18nConfirmDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController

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

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController.filterRentPackages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController.getRentPackagesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentPrices, currentRentInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController.getRentPriceOfPackage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, rentType, packageID, package)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getDismissedTankmen", 
    "getMaxTankmenBufferLength", 
    "getTankmenBeingDeleted", 
    "getTankmenDeletedBySelling", 
    "onRestoreChangeNotify", 
    "onTankmenBufferUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController.getDismissedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController.getMaxTankmenBufferLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController.getTankmenBeingDeleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController.getTankmenDeletedBySelling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "addTradeInPriceIfNeeded", 
    "getAllPossibleVehiclesToBuy", 
    "getAllPossibleVehiclesToSell", 
    "getConfig", 
    "getExpirationTime", 
    "getPossibleVehiclesToBuy", 
    "getSelectedVehicleToBuy", 
    "getSelectedVehicleToSell", 
    "getTradeInDiscounts", 
    "getTradeInPrice", 
    "getVehiclesToBuy", 
    "getVehiclesToSell", 
    "hasAvailableOffer", 
    "isEnabled", 
    "selectVehicleToBuy", 
    "selectVehicleToSell", 
    "validatePossibleVehicleToBuy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.addTradeInPriceIfNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getAllPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getAllPossibleVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getExpirationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getPossibleVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getSelectedVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getSelectedVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getTradeInDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getTradeInPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getVehiclesToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToSell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getVehiclesToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, respectSelectedVehicleToBuy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.hasAvailableOffer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.selectVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.selectVehicleToSell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.validatePossibleVehicleToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ItemPrice__defPrice", 
    "_ItemPrice__price", 
    "defPrice", 
    "getActionPrc", 
    "getActionPrcAsMoney", 
    "getCurrency", 
    "isActionPrice", 
    "isDefined", 
    "price"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.defPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.getActionPrc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.getActionPrcAsMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.isActionPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU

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

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money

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

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1494, 
  "attribute_names": [
    "ACCOUNT_WAS_RESTORED", 
    "ACHIEVEMENTS_SERVER_ERROR", 
    "ACTIONACHIEVEMENTS_TITLE", 
    "ACTIONACHIEVEMENT_TITLE", 
    "ADD_TANKMAN_SKILLS_SERVER_ERROR", 
    "ADD_TANKMAN_SKILLS_SUCCESS", 
    "ADD_TANKMAN_SKILL_INVALID_VEHICLE", 
    "ADD_TANKMAN_SKILL_SERVER_ERROR", 
    "ADD_TANKMAN_SKILL_SUCCESS", 
    "ADD_TANKMAN_SKILL_VEHICLE_LOCKED", 
    "ADD_TANKMAN_SKILL_VEHICLE_NEED_REPAIR", 
    "ALL_ENUM", 
    "ANOTHER_PERIPHERY", 
    "ARENA_START_ERRORS_JOIN_ACCOUNT_LOCK", 
    "ARENA_START_ERRORS_JOIN_CANNOT_CREATE", 
    "ARENA_START_ERRORS_JOIN_COOLDOWN", 
    "ARENA_START_ERRORS_JOIN_EVENT_DISABLED", 
    "ARENA_START_ERRORS_JOIN_NOT_FOUND", 
    "ARENA_START_ERRORS_JOIN_NO_READYVEHICLE", 
    "ARENA_START_ERRORS_JOIN_NO_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_PRIVACY", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FAILURE", 
    "ARENA_START_ERRORS_JOIN_QUEUE_FULL", 
    "ARENA_START_ERRORS_JOIN_TEAM_IS_FULL", 
    "ARENA_START_ERRORS_JOIN_TIME_OUT", 
    "ARENA_START_ERRORS_JOIN_WRONG_ACCOUNT_TYPE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARENA_STATE", 
    "ARENA_START_ERRORS_JOIN_WRONG_ARGS", 
    "ARENA_START_ERRORS_JOIN_WRONG_BATTLE_ID", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_KNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_PERIPHERY_UNKNOWN", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE", 
    "ARENA_START_ERRORS_JOIN_WRONG_VEHICLE_LVL", 
    "ARENA_START_ERRORS_KICK_ARENA_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_AVATAR_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_BASEAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CELLAPP_CRASH", 
    "ARENA_START_ERRORS_KICK_CREATOR_LEFT", 
    "ARENA_START_ERRORS_KICK_FINISHED", 
    "ARENA_START_ERRORS_KICK_PLAYERKICK", 
    "ARENA_START_ERRORS_KICK_PREBATTLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_KICK_TIMEOUT", 
    "ARENA_START_ERRORS_KICK_UNKNOWN_FAILURE", 
    "ARENA_START_ERRORS_KICK_VEHICLE_CREATION_FAILURE", 
    "ARENA_START_ERRORS_PRB_KICK_TIMEOUT", 
    "ARTEFACT_APPLY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_APPLY_INVALID_VEHICLE", 
    "ARTEFACT_APPLY_MONEY_SUCCESS", 
    "ARTEFACT_APPLY_SERVER_ERROR", 
    "ARTEFACT_APPLY_SUCCESS", 
    "ARTEFACT_APPLY_VEHICLE_LOCKED", 
    "ARTEFACT_APPLY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "ARTEFACT_BUY_INVALID_MODULE", 
    "ARTEFACT_BUY_INVALID_VEHICLE", 
    "ARTEFACT_BUY_NOT_ENOUGH_CREDITS", 
    "ARTEFACT_BUY_NOT_ENOUGH_CRYSTAL", 
    "ARTEFACT_BUY_NOT_ENOUGH_EVENTCOIN", 
    "ARTEFACT_BUY_NOT_ENOUGH_GOLD", 
    "ARTEFACT_BUY_SERVER_ERROR", 
    "ARTEFACT_BUY_SERVER_ERROR_CENTERDOWN", 
    "ARTEFACT_BUY_SUCCESS", 
    "ARTEFACT_BUY_VEHICLE_LOCKED", 
    "ARTEFACT_BUY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_BUY_WALLET_NOT_AVAILABLE", 
    "ARTEFACT_DECONSTRUCTINGMULT_SUCCESS", 
    "ARTEFACT_DECONSTRUCTING_INVALID_MODULE", 
    "ARTEFACT_DECONSTRUCTING_SERVER_ERROR", 
    "ARTEFACT_DECONSTRUCTING_SUCCESS", 
    "ARTEFACT_DEMOUNT_ERROR_NOT_ENOUGH_RESOURCES", 
    "ARTEFACT_DESTROY_INVALID_VEHICLE", 
    "ARTEFACT_DESTROY_SERVER_ERROR", 
    "ARTEFACT_DESTROY_SUCCESS", 
    "ARTEFACT_DESTROY_VEHICLE_LOCKED", 
    "ARTEFACT_DESTROY_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_DEMOUNT_KIT_SUCCESS", 
    "ARTEFACT_REMOVE_INCOMPATIBLEEQS", 
    "ARTEFACT_REMOVE_INVALID_VEHICLE", 
    "ARTEFACT_REMOVE_MONEY_SUCCESS", 
    "ARTEFACT_REMOVE_SERVER_ERROR", 
    "ARTEFACT_REMOVE_SUCCESS", 
    "ARTEFACT_REMOVE_VEHICLE_LOCKED", 
    "ARTEFACT_REMOVE_VEHICLE_NEED_REPAIR", 
    "ARTEFACT_REMOVE_WOT_PLUS_SUCCESS", 
    "ARTEFACT_SELL_INVALID_MODULE", 
    "ARTEFACT_SELL_SERVER_ERROR", 
    "ARTEFACT_SELL_SUCCESS", 
    "ARTEFACT_UPGRADE_SERVER_ERROR", 
    "ARTEFACT_UPGRADE_SUCCESS", 
    "ARTEFACT_UPGRADE_SUCCESS_ANALOGWASDEMOUNTED", 
    "ARTEFACT_UPGRADE_VEHICLE_NEED_REPAIR", 
    "BADGES_SELECT_SERVER_ERROR", 
    "BADGES_SELECT_SERVER_ERROR_COOLDOWN", 
    "BATTLEABILITIES_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_ERROR", 
    "BATTLEBOOSTERS_APPLY_NOT_ENOUGH_MONEY", 
    "BATTLEBOOSTERS_APPLY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_BUY_CREDITS_ERROR", 
    "BATTLEBOOSTER_BUY_CRYSTAL_ERROR", 
    "BATTLEBOOSTER_BUY_ERROR_NOT_FOR_THIS_VEHICLE_TYPE", 
    "BATTLEBOOSTER_BUY_EVENTCOIN_ERROR", 
    "BATTLEBOOSTER_BUY_GOLD_ERROR", 
    "BATTLEBOOSTER_BUY_INVALID_MODULE", 
    "BATTLEBOOSTER_BUY_INVALID_VEHICLE", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_CRYSTAL", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_EVENTCOIN", 
    "BATTLEBOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR", 
    "BATTLEBOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BATTLEBOOSTER_BUY_SUCCESS", 
    "BATTLEBOOSTER_BUY_VEHICLE_LOCKED", 
    "BATTLEBOOSTER_BUY_VEHICLE_NEED_REPAIR", 
    "BATTLEBOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BATTLEBOOSTER_SELL_SERVER_ERROR", 
    "BATTLEBOOSTER_SELL_SUCCESS", 
    "BATTLEPASSH_GAMEMODEENABLED_HEADER", 
    "BATTLEPASSH_SEASONEND_TEXT", 
    "BATTLEPASSH_SWITCH_DISABLE_BODY", 
    "BATTLEPASSH_SWITCH_DISABLE_TITLE", 
    "BATTLEPASSH_SWITCH_ENABLED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_BODY", 
    "BATTLEPASSH_SWITCH_STARTED_TITLE", 
    "BATTLEPASSLEVELS_BUY_SERVER_ERROR", 
    "BATTLEPASS_ACTIVATECHAPTER_SUCCESS", 
    "BATTLEPASS_BUY_SERVER_ERROR", 
    "BATTLEPASS_EXTRAFINISH_BODY", 
    "BATTLEPASS_EXTRAFINISH_HEADER", 
    "BATTLEPASS_EXTRASTARTED_BODY", 
    "BATTLEPASS_EXTRASTARTED_HEADER", 
    "BATTLEPASS_EXTRAWILLENDSOON_BODY", 
    "BATTLEPASS_EXTRAWILLENDSOON_HEADER", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_22", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_27", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_37", 
    "BATTLEPASS_GAMEMODEENABLED_BODY_43", 
    "BATTLEPASS_GAMEMODEENABLED_HEADER", 
    "BATTLEPASS_REWARDCHOICE_ERROR", 
    "BATTLEPASS_SEASONEND_TEXT", 
    "BATTLEPASS_SWITCHCHAPTER_ERROR", 
    "BATTLEPASS_SWITCHCHAPTER_REMINDER", 
    "BATTLEPASS_SWITCHCHAPTER_SUCCESS", 
    "BATTLEPASS_SWITCH_DISABLE_BATTLE_ROYALE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_COMP7_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_DISABLE_RANKED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7LIGHT_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_COMP7_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_EPICBATTLE_BODY", 
    "BATTLEPASS_SWITCH_ENABLED_RANKED_BODY", 
    "BATTLEPASS_SWITCH_PAUSE_BODY", 
    "BATTLEPASS_SWITCH_STARTED_BODY", 
    "BATTLEPASS_SWITCH_STARTED_TITLE", 
    "BATTLERESULTS_SHARING_SUCCESS", 
    "BATTLESESSION_ERROR_ADDOBSERVER", 
    "BATTLESESSION_ERROR_ADDPLAYER", 
    "BATTLESESSION_ERROR_INSUFFICIENTROLE", 
    "BATTLESESSION_ERROR_LIMITS", 
    "BATTLESESSION_KICKEDFROMQUEUE", 
    "BATTLESESSION_MEMBERJOINED", 
    "BATTLESESSION_MEMBERLEAVE", 
    "BATTLESESSION_MEMBERNOTREADY", 
    "BATTLESESSION_MEMBEROFFLINE", 
    "BATTLESESSION_MEMBERREADY", 
    "BATTLE_REQUEST_SEND_INVITES", 
    "BLUEPRINTS_CONVERSION_DISABLE", 
    "BLUEPRINTS_CONVERSION_ERROR", 
    "BLUEPRINTS_SWITCH_OFF", 
    "BLUEPRINTS_SWITCH_ON", 
    "BONUSES_BOOSTER_VALUE", 
    "BOOSTER_ACTIVATE_ALREADY_USED", 
    "BOOSTER_ACTIVATE_DISABLED", 
    "BOOSTER_ACTIVATE_EXCEPTION", 
    "BOOSTER_ACTIVATE_NO_BOOSTERS", 
    "BOOSTER_ACTIVATE_SERVER_ERROR", 
    "BOOSTER_ACTIVATE_SUCCESS", 
    "BOOSTER_ACTIVATE_WRONG_ARGS", 
    "BOOSTER_BUY_NOT_ENOUGH_CREDITS", 
    "BOOSTER_BUY_NOT_ENOUGH_GOLD", 
    "BOOSTER_BUY_SERVER_ERROR", 
    "BOOSTER_BUY_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_BUY_SUCCESS", 
    "BOOSTER_BUY_WALLET_NOT_AVAILABLE", 
    "BOOSTER_SELL_SERVER_ERROR", 
    "BOOSTER_SELL_SERVER_ERROR_CENTERDOWN", 
    "BOOSTER_SELL_SUCCESS", 
    "BUTTONS_GOTOPOLL", 
    "BUY_AND_EQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_EQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_EQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_EQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_EQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_EQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_EQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_AND_REEQUIP_TANKMAN_FORBIDDEN", 
    "BUY_AND_REEQUIP_TANKMAN_FREE_TANKMEN_LIMIT", 
    "BUY_AND_REEQUIP_TANKMAN_INVALID_VEHICLE", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_CREDITS", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_GOLD", 
    "BUY_AND_REEQUIP_TANKMAN_NOT_ENOUGH_SPACE", 
    "BUY_AND_REEQUIP_TANKMAN_SERVER_ERROR", 
    "BUY_AND_REEQUIP_TANKMAN_VEHICLE_LOCKED", 
    "BUY_AND_REEQUIP_TANKMAN_WALLET_NOT_AVAILABLE", 
    "BUY_FREE_VEHICLE_LIMIT_ERROR", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_CREDITS", 
    "BUY_TANKMEN_BERTHS_NOT_ENOUGH_GOLD", 
    "BUY_TANKMEN_BERTHS_SERVER_ERROR", 
    "BUY_TANKMEN_BERTHS_SUCCESS", 
    "BUY_TANKMEN_BERTHS_WALLET_NOT_AVAILABLE", 
    "BUY_VEHICLE_SLOT_ERROR", 
    "BUY_VEHICLE_SLOT_ERROR2", 
    "CHALLENGES_ACTIVATE_SERVERERROR", 
    "CHALLENGES_ACTIVATE_SUCCESS_TEXT", 
    "CHALLENGES_ACTIVATE_SUCCESS_TITLE", 
    "CHALLENGES_CHALLENGEEND_BUTTON", 
    "CHALLENGES_CHALLENGEEND_TEXT", 
    "CHALLENGES_CHALLENGEEND_TITLE", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_HEADER", 
    "CHALLENGES_CHALLENGEMISSIONCOMPLETE_TEXT", 
    "CHALLENGES_FORMATTER_SPENT_CREDITS", 
    "CHALLENGES_FORMATTER_SPENT_CRYSTAL", 
    "CHALLENGES_FORMATTER_SPENT_GOLD", 
    "CHALLENGES_RESTART_FREE_TEXT", 
    "CHALLENGES_RESTART_FREE_TITLE", 
    "CHALLENGES_RESTART_PAID_TITLE", 
    "CHALLENGES_RESTART_SERVERERROR", 
    "CHALLENGES_SERVERERROR_COOLDOWN", 
    "CHALLENGES_SURRENDER_SERVERERROR", 
    "CHALLENGES_SURRENDER_SUCCESS_TEXT", 
    "CHANGE_TANKMAN_ROLE_FORBIDDEN", 
    "CHANGE_TANKMAN_ROLE_INVALID_ROLE", 
    "CHANGE_TANKMAN_ROLE_INVALID_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_CREDITS", 
    "CHANGE_TANKMAN_ROLE_NOT_ENOUGH_GOLD", 
    "CHANGE_TANKMAN_ROLE_NO_VEHICLE", 
    "CHANGE_TANKMAN_ROLE_SERVER_ERROR", 
    "CHANGE_TANKMAN_ROLE_SLOT_IS_TAKEN", 
    "CHANGE_TANKMAN_ROLE_WALLET_NOT_AVAILABLE", 
    "CHARGE_CREDITS_ERROR", 
    "CHARGE_CREDITS_ERROR_CREDITS", 
    "CHARGE_CREDITS_ERROR_GOLD", 
    "CHARGE_INVENTORY_ERROR", 
    "CHARGE_MONEY_SPENT", 
    "CHARGE_SERVER_ERROR", 
    "CHARGE_SERVER_ERROR_SAVE", 
    "CHARGE_SUCCESS", 
    "CHARGE_SUCCESS_SAVE", 
    "CHECKOUT_ERROR", 
    "CLANS_ISCLANPROFILEDISABLED", 
    "CLANS_NOTIFICATIONS_ACCEPT", 
    "CLANS_NOTIFICATIONS_ALREADYINVITESENT", 
    "CLANS_NOTIFICATIONS_DECLINE", 
    "CLANS_NOTIFICATIONS_FROM", 
    "CLANS_NOTIFICATIONS_INFO", 
    "CLANS_NOTIFICATIONS_INVITE", 
    "CLANS_NOTIFICATIONS_INVITEACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITEDECLINED", 
    "CLANS_NOTIFICATIONS_INVITES", 
    "CLANS_NOTIFICATIONS_INVITESENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESENT", 
    "CLANS_NOTIFICATIONS_INVITESSENDERROR", 
    "CLANS_NOTIFICATIONS_INVITESSENT", 
    "CLANS_NOTIFICATIONS_INVITES_TURNOFF", 
    "CLANS_NOTIFICATIONS_INVITES_WATCHINVITES", 
    "CLANS_NOTIFICATIONS_INVITE_ACCEPTED", 
    "CLANS_NOTIFICATIONS_INVITE_DECLINED", 
    "CLANS_NOTIFICATIONS_INVITE_EXPIRED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPACCEPTED", 
    "CLANS_NOTIFICATIONS_PERSONAL_APPDECLINED", 
    "CLANS_NOTIFICATIONS_REQUEST", 
    "CLANS_NOTIFICATIONS_REQUESTS", 
    "CLANS_NOTIFICATIONS_REQUESTSENT", 
    "CLANS_NOTIFICATIONS_REQUESTS_WATCHREQUESTS", 
    "CLANS_NOTIFICATIONS_REQUEST_ACCEPTED", 
    "CLANS_NOTIFICATIONS_REQUEST_DECLINED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_ALREADY_INVITED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_DOES_NOT_MEET_REQUIREMENTS", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_COOLDOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IN_UNKNOWN", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_BANNED", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_IN_CLAN_ALREADY", 
    "CLANS_REQUEST_ERRORS_ACCOUNT_IS_NOT_IN_CLAN", 
    "CLANS_REQUEST_ERRORS_APPLICATION_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_APPLICATION_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_BAD_REQUEST", 
    "CLANS_REQUEST_ERRORS_CANT_SEND_INVITES", 
    "CLANS_REQUEST_ERRORS_CLAN_CONSCRIPTION_CLOSED", 
    "CLANS_REQUEST_ERRORS_CLAN_DOES_NOT_EXIST", 
    "CLANS_REQUEST_ERRORS_CLAN_HAS_NOT_FREE_SPACE", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_DISBANDED", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_FULL", 
    "CLANS_REQUEST_ERRORS_CLAN_IS_NOT_ACTIVE", 
    "CLANS_REQUEST_ERRORS_DEFAULT", 
    "CLANS_REQUEST_ERRORS_EXPORTER_ERROR_WAS_OCCURRED", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN", 
    "CLANS_REQUEST_ERRORS_FORBIDDEN_ACCOUNT_TYPE", 
    "CLANS_REQUEST_ERRORS_GLOBAL_MAP_ERROR_WAS_OCCURRED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.getRankedNotificationBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, extra, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.getWalletStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.prebattle_request_name

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.unit_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.unit_notification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.unit_notification_divisiontype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.unit_warnings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.unitbrowser_errors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS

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

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VEHICLE_BUY_WINDOW_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CONTENT_BUY_TRADE_IN_CONTAINER_VIEW_UI", 
    "CONTENT_BUY_VIEW_UI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "VEHICLE_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_VehicleBuyWindow__getTradeInContentFields", 
    "_VehicleBuyWindow__getTradeInGuiFields", 
    "_VehicleBuyWindow__onRentChange", 
    "_VehicleBuyWindow__requestForMoneyObtain", 
    "_VehicleBuyWindow__setCreditsCallBack", 
    "_VehicleBuyWindow__setGoldCallBack", 
    "_VehicleBuyWindow__setTradeOffVehicle", 
    "_VehicleBuyWindow__updateButtons", 
    "_addPriceBlock", 
    "_dispose", 
    "_getAmmoPrice", 
    "_getBuyContentData", 
    "_getContentFields", 
    "_getContentLinkageFields", 
    "_getCrewPrice", 
    "_getGuiFields", 
    "_getItemPriceActionData", 
    "_getObtainVehicleProcessor", 
    "_getOptainHeaderData", 
    "_getRentData", 
    "_getSetupPrice", 
    "_getSlotPrice", 
    "_getVehiclePrice", 
    "_initData", 
    "_isSubmitBtnEnabled", 
    "_isTradeIn", 
    "_populate", 
    "itemsCache", 
    "lobbyContext", 
    "onTradeInClearVehicle", 
    "onWindowClose", 
    "rentals", 
    "selectTab", 
    "stateChange", 
    "submit", 
    "tradeIn"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__getTradeInContentFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__getTradeInGuiFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__onRentChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__requestForMoneyObtain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__setCreditsCallBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, credit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__setGoldCallBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__setTradeOffVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._addPriceBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, vehicle, vehiclePricesActionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getAmmoPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getBuyContentData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, stats, isTradeIn)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getContentFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getContentLinkageFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getCrewPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getGuiFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getItemPriceActionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getObtainVehicleProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getOptainHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getRentData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehiclePricesActionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getSetupPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getSlotPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getVehiclePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._initData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._isSubmitBtnEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._isTradeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow.onTradeInClearVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow.selectTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow.stateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "as_setCreditsS", 
    "as_setGoldS", 
    "as_setInitDataS", 
    "as_setStateS", 
    "as_setTradeInWarningMessagegeS", 
    "as_updateTradeOffVehicleS", 
    "onTradeInClearVehicle", 
    "selectTab", 
    "stateChange", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.as_setCreditsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.as_setGoldS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gold)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.as_setStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, academyEnabled, schoolEnabled, freeEnabled, submitEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.as_setTradeInWarningMessagegeS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.as_updateTradeOffVehicleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleBuyTradeOffVo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.onTradeInClearVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.selectTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.stateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleBuyWindowState(buyAmmo, buySlot, crewType, rentID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "buyAmmo", 
    "buySlot", 
    "crewType", 
    "rentID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleBuyWindowState object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleBuyWindowState object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState.buyAmmo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState.buySlot

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState.crewType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState.rentID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_errorHandler", 
    "_getApplyingConsumables", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._errorHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._getApplyingConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._getPluginsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._getSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehicleRenter__getRentPrice", 
    "_errorHandler", 
    "_getApplyingConsumables", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._VehicleRenter__getRentPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rentID, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._getApplyingConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._getPluginsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._getSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_errorHandler", 
    "_getPluginsList", 
    "_getPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleBuyer"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor._getPluginsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor._getSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_VehicleRestoreWindow__onRestoreChange", 
    "_addPriceBlock", 
    "_dispose", 
    "_getContentFields", 
    "_getGuiFields", 
    "_getItemPriceActionData", 
    "_getObtainVehicleProcessor", 
    "_getVehiclePrice", 
    "_isTradeIn", 
    "_populate", 
    "restore"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._VehicleRestoreWindow__onRestoreChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._addPriceBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result, vehicle, vehiclePricesActionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._getContentFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._getGuiFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._getItemPriceActionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._getObtainVehicleProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._getVehiclePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._isTradeIn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_VehicleSlotBuyer__getSlotPrice", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer._VehicleSlotBuyer__getSlotPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_VehicleTradeInProcessor__tradeIn", 
    "_getBuyingFunc", 
    "_getPluginsList", 
    "_getPrice"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor._getBuyingFunc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor._getPluginsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor._getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows._TABS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "BUY", 
    "TRADE", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.isWithinMaxRentTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (maxRentDuration, rentLeftTime, daysToRent)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.makeVehicleVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.moneyWithIcon

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.neutral

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.packActionTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.packItemActionTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.packItemRentActionTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.parseRentID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rentID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.showBuyGoldForVehicleWebOverlay

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.showI18nConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.showVehicleReceivedResultMessages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._getSysMsgType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._getPluginsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._getPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyer._getApplyingConsumables (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.DIALOGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.DIALOGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.DIALOGS.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.DIALOGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.DIALOGS.vehicleselldialog_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.I18nConfirmDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VEHICLE_BUY_WINDOW_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController.getRentPriceOfPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController.getRentPackagesInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRentalsController.filterRentPackages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.unit_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.unitbrowser_errors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.prebattle_request_name (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.getWalletStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.unit_warnings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.unit_notification_divisiontype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.getRankedNotificationBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SYSTEM_MESSAGES.unit_notification (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getAllPossibleVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.addTradeInPriceIfNeeded (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getAllPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getSelectedVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.hasAvailableOffer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getTradeInDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getExpirationTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.selectVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getSelectedVehicleToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getTradeInPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.validatePossibleVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getVehiclesToSell (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getPossibleVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.getVehiclesToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ITradeInController.selectVehicleToBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer._VehicleSlotBuyer__getSlotPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleSlotBuyer._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows._TABS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState.buySlot (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState.crewType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState.buyAmmo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowState.rentID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController.getDismissedTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController.getTankmenBeingDeleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController.getMaxTankmenBufferLength (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IRestoreController.getTankmenDeletedBySelling (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ACTION_TOOLTIPS_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.as_setGoldS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.as_setStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.stateChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.as_updateTradeOffVehicleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.as_setTradeInWarningMessagegeS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.selectTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.onTradeInClearVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindowMeta.as_setCreditsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleReceiveProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._getSysMsgType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._getPluginsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._VehicleRenter__getRentPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._getPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRenter._getApplyingConsumables (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleTradeInProcessorBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor._getPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor._getPluginsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleTradeInProcessor._getBuyingFunc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.VehicleBuyWindowMeta.VehicleBuyWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__updateButtons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow.stateChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getItemPriceActionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getOptainHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__setCreditsCallBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._isTradeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__getTradeInContentFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getCrewPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__onRentChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getContentLinkageFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getObtainVehicleProcessor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__getTradeInGuiFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._addPriceBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getVehiclePrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow.selectTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._isSubmitBtnEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getSetupPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getContentFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getGuiFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._initData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getSlotPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getBuyContentData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getRentData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__setGoldCallBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._getAmmoPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow.onTradeInClearVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__requestForMoneyObtain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow._VehicleBuyWindow__setTradeOffVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyWindow (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._getGuiFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._getContentFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._getObtainVehicleProcessor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._getItemPriceActionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._VehicleRestoreWindow__onRestoreChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._addPriceBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._isTradeIn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreWindow._getVehiclePrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleBuyEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.DIALOG_BUTTON_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleBuyer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor._getPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor._getPluginsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor._getSysMsgType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.VehicleRestoreProcessor._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.price (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.defPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.getActionPrcAsMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.getActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_obtain_windows.ItemPrice.isActionPrice (Runtime class dictionary)