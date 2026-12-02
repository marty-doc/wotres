# gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta
- **Objects:** 350
- **Updated:** 2026-12-02 11:00:59

## Objects

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/dialogs/ExchangeDialogMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 84, 
  "attribute_names": [
    "CONFIRM_EXCHANGE_DIALOG_TYPES", 
    "ColorSchemeManager", 
    "Currency", 
    "DIALOGS", 
    "EXCHANGE_RATE_FREE_XP_NAME", 
    "EXCHANGE_RATE_GOLD_NAME", 
    "Event", 
    "ExchangeCreditsForSlotMeta", 
    "ExchangeCreditsMultiItemsMeta", 
    "ExchangeCreditsSingleItemMeta", 
    "ExchangeCreditsSingleItemModalMeta", 
    "ExchangeCreditsWebProductMeta", 
    "ExchangeDiscountType", 
    "ExchangeXpMeta", 
    "GUI_ITEM_TYPE", 
    "GoldToCreditsExchanger", 
    "I18N_EXCHANGENONEEDTEXT_KEY", 
    "I18N_GOLDNOTENOUGHTEXT_KEY", 
    "I18N_NEEDGOLDTEXT_KEY", 
    "I18N_NEEDITEMSSTEPPERTITLE_KEY", 
    "I18N_NEEDITEMSTEXT_KEY", 
    "I18nConfirmDialogMeta", 
    "ICON_TEXT_FRAMES", 
    "IExchangeRatesWithDiscountsProvider", 
    "IItemsCache", 
    "IWalletController", 
    "InfoItemBase", 
    "MAX_SHOW_DISCOUNTS_INDEX", 
    "MENU", 
    "Money", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "RestoreExchangeCreditsMeta", 
    "STEP_SIZE", 
    "ScopeTemplates", 
    "TEXT_COLOR_ID_CREDITS", 
    "TEXT_COLOR_ID_XP", 
    "TEXT_MANAGER_STYLES", 
    "UnlockStats", 
    "_ExchangeCreditsForSlotSubmitter", 
    "_ExchangeCreditsSubmitter", 
    "_ExchangeCreditsSubscriber", 
    "_ExchangeDialogMeta", 
    "_ExchangeItem", 
    "_ExchangeRate", 
    "_ExchangeSubmitterBase", 
    "_ExchangeXpSubmitter", 
    "_GoldToCreditsExchangeRate", 
    "_MultipleExchangeItem", 
    "_RestoreExchangeCreditsSubmitter", 
    "_SingleExchangeItem", 
    "_SlotExchangeItem", 
    "_SlotInfoItem", 
    "_WebProductCreditsExchangeSubmitter", 
    "_WebProductExchangeItem", 
    "_WebProductInfoItem", 
    "_XpTranslationExchangeRate", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "calculateMaxPossibleFreeXp", 
    "decorators", 
    "dependency", 
    "events", 
    "g_clientUpdateManager", 
    "getCurrentTime", 
    "getDiscountsRequiredForExchange", 
    "handleUserValuesInput", 
    "i18n", 
    "icons", 
    "makeError", 
    "operator", 
    "showExchangeXPDialogWindow", 
    "text_styles", 
    "wg_async", 
    "wg_await"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.CONFIRM_EXCHANGE_DIALOG_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "EXCHANGE_NOT_NEEED_STATE", 
    "MODULE_ICON", 
    "NORMAL_STATE", 
    "NOT_ENOUGH_GOLD_STATE", 
    "PLATFORM_PACK_ICON", 
    "TYPE_CREDITS_EXCHANGE", 
    "TYPE_DETAILED_XP_EXCHANGE", 
    "TYPE_XP_EXCHANGE", 
    "VEHICLE_ICON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ColorSchemeManager__onAccountSettingsChange", 
    "_dispose", 
    "_makeAdjustTuple", 
    "_makeRGB", 
    "_packRGB", 
    "_populate", 
    "getColorGroup", 
    "getColorScheme", 
    "getIsColorBlind", 
    "getRGBA", 
    "settingsCore", 
    "update"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.ColorSchemeManagerMeta.ColorSchemeManagerMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._ColorSchemeManager__onAccountSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._makeAdjustTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subScheme)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._makeRGB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subScheme)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._packRGB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rgba)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getColorGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getColorScheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schemeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getIsColorBlind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getRGBA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, schemeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS.vehicleselldialog_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.EXCHANGE_RATE_FREE_XP_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

experience_translation

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.EXCHANGE_RATE_GOLD_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gold_exchange

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getSubmitterType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta._getSubmitterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getSubmitterType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta._getSubmitterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_ExchangeCreditsSingleItemMeta__checkInventory", 
    "_getSubmitterType", 
    "destroy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta._ExchangeCreditsSingleItemMeta__checkInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta._getSubmitterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemModalMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getEventType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemModalMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemModalMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getItemIconType", 
    "_getSubmitterType", 
    "getEventType", 
    "itemsCache"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta._getItemIconType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta._getSubmitterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeDiscountType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "LIMITED", 
    "UNLIMITED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeDiscountType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeDiscountType"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_ExchangeXpMeta__checkUnlocks", 
    "_ExchangeXpMeta__exchangeRatesProvider", 
    "_getSubmitterType", 
    "destroy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta._ExchangeXpMeta__checkUnlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta._getSubmitterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_GoldToCreditsExchanger__exchangeRatesProvider", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18N_GOLDNOTENOUGHTEXT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{0:>s}/goldNotEnoughText

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18N_NEEDGOLDTEXT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{0:>s}/needGoldText

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18N_NEEDITEMSSTEPPERTITLE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{0:>s}/needItemsStepperTitle

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18N_NEEDITEMSTEXT_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

{0:>s}/needItemsText

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18nConfirmDialogMeta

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ICON_TEXT_FRAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "ACTION_XP_FACTOR", 
    "ALERT", 
    "ARROW_DOWN", 
    "ARROW_DOWN_DISABLED", 
    "ARROW_UP", 
    "ATTENTION", 
    "BONUS_BATTLE", 
    "BPBIT", 
    "BPCOIN", 
    "CLASS1", 
    "CLASS2", 
    "CLASS3", 
    "CLASS4", 
    "CREDITS", 
    "CREDITS_BIG", 
    "CRYSTAL", 
    "DEFRES", 
    "DOUBLE_XP_FACTOR", 
    "ELITE", 
    "ELITE_TANK_XP", 
    "ELITE_XP", 
    "EMPTY", 
    "EQUIP_COIN", 
    "EQUIP_COIN_BIG", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GOLD_BIG", 
    "GOLD_DISCOUNT", 
    "LOCK", 
    "RANKED_POINTS", 
    "RENTALS", 
    "REWARD_SHEET", 
    "TANK_DAILYXPFACTOR", 
    "TANK_UNLOCK_PRICE", 
    "TRADE", 
    "VCOIN", 
    "WDR_COIN", 
    "XP", 
    "XP_PRICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "itemTypeID", 
    "itemTypeName", 
    "userName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MAX_SHOW_DISCOUNTS_INDEX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.R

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.STEP_SIZE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.TEXT_COLOR_ID_CREDITS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

textColorCredits

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.TEXT_COLOR_ID_XP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

textColorXp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.TEXT_MANAGER_STYLES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "ALERT_TEXT", 
    "COUNTER_LABEL_TEXT", 
    "COUNTER_TEXT", 
    "CREDITS_TEXT", 
    "CREDITS_TEXT_BIG", 
    "DEFRES_TEXT", 
    "DISABLED_TEXT", 
    "EPIC_TITLE", 
    "EPIC_TITLE_YELLOW", 
    "ERROR_TEXT", 
    "ERR_CURRENCY_TEXT_BIG", 
    "EXP_TEXT", 
    "GOLD_TEXT", 
    "GOLD_TEXT_BIG", 
    "GRAND_TITLE", 
    "GRAND_TITLE_TK", 
    "GRAND_TITLE_YELLOW", 
    "HERO_TITLE", 
    "HERO_TITLE_TK", 
    "HERO_TITLE_YELLOW", 
    "HIGHLIGHT_TEXT", 
    "HIGH_TITLE", 
    "MAIN_BIG_TEXT", 
    "MAIN_TEXT", 
    "MIDDLE_TITLE", 
    "MISSION_STATUS_AVAILABLE", 
    "MISSION_STATUS_UNAVAILABLE", 
    "NEUTRAL_TEXT", 
    "NEUTRAL_TEXT_BIG", 
    "PLAYER_OFFLINE", 
    "PLAYER_ONLINE", 
    "PREMIUM_VEHICLE_NAME", 
    "PROMO_SUB_TITLE", 
    "PROMO_TITLE", 
    "STANDARD_TEXT", 
    "STATS_TEXT", 
    "STATUS_ATTENTION", 
    "STATUS_CRITICAL_TEXT", 
    "STATUS_INFO_TEXT", 
    "STATUS_WARNING_TEXT", 
    "SUCCESS_TEXT", 
    "SUPER_PROMO_TITLE", 
    "TUTORIAL_TEXT", 
    "VEHICLE_NAME", 
    "VEHICLE_STATUS_CRITICAL_TEXT", 
    "VEHICLE_STATUS_CRITICAL_TEXT_SMALL", 
    "VEHICLE_STATUS_INFO_TEXT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehTotalXP", 
    "getVehXP", 
    "isSeqUnlocked", 
    "isUnlocked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.getVehTotalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.getVehXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.isSeqUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsForSlotSubmitter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getResourceToExchange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsForSlotSubmitter._getResourceToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsForSlotSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getColorScheme", 
    "_getCurrencyFormat", 
    "_getCurrencyIconPath", 
    "_getCurrencyIconStr", 
    "_getExchangeRateItemsIcon", 
    "_getInfoItem", 
    "_getMaxExchangeValue", 
    "_getNeedItemsType", 
    "_getRateToColorScheme", 
    "_getResourceToExchange", 
    "_getType", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase", 
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getColorScheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getCurrencyFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getCurrencyIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getCurrencyIconStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getExchangeRateItemsIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getInfoItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getMaxExchangeValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getNeedItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getRateToColorScheme

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getResourceToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ExchangeCreditsSubscriber__exchangeRatesProvider", 
    "_onStatsChanged", 
    "destroy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber._onStatsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_getExchangeBlockData", 
    "_getGoldToExchange", 
    "_getGoldToExchangeTxt", 
    "_getItemIcon", 
    "_getItemIconType", 
    "_getRGB", 
    "_getResourceToExchangeTxt", 
    "_getState", 
    "_getSubmitter", 
    "_getSubmitterType", 
    "_isEnoughGold", 
    "_makeString", 
    "_needItemsType", 
    "_onStatsChanged", 
    "calculateResourceToExchange", 
    "destroy", 
    "discountsAmountAppliedForExchange", 
    "getEventType", 
    "getExchangeProvider", 
    "getExchangeType", 
    "getResourceAmountToExchangeForGold", 
    "getResourceToExchange", 
    "getType", 
    "getTypeCompDescr", 
    "itemsCache", 
    "makeVO", 
    "submit", 
    "wallet"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getExchangeBlockData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resToExchange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getGoldToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resToExchange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getGoldToExchangeTxt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resToExchange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getItemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getItemIconType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getRGB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, colorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getResourceToExchangeTxt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resToExchange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resToExchange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getSubmitter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getSubmitterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._isEnoughGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resToExchange)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._makeString

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._needItemsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._onStatsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.calculateResourceToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.discountsAmountAppliedForExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getExchangeProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getExchangeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getResourceAmountToExchangeForGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getResourceToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getTypeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_getInfoItem", 
    "count", 
    "doAction", 
    "infoItem", 
    "itemCD", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem._getInfoItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.count

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action, resultType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.infoItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_calculateResourceToExchange", 
    "_discountsAmountAppliedForExchange", 
    "_exchangeRate", 
    "_getBaseExchangeRate", 
    "_getExchangeRate", 
    "_getExchangeRateDiscount", 
    "_getExchangeRateDiscountLimit", 
    "_getGoldToExchange", 
    "_getMainResourceAmountForGold", 
    "_getResourceAmountToExchangeForGold", 
    "_isExchangeRateDiscountAvailable", 
    "_isExchangeRateDiscountLimited", 
    "baseExchangeRate", 
    "calculateResourceToExchange", 
    "discountsAmountAppliedForExchange", 
    "exchangeRate", 
    "exchangeRateDiscount", 
    "exchangeRateDiscountLimit", 
    "exchangeRatesProvider", 
    "getExchangeType", 
    "getGoldToExchange", 
    "getResourceAmountToExchangeForGold", 
    "isExchangeRateDiscountAvailable", 
    "isExchangeRateDiscountLimited", 
    "itemsCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._calculateResourceToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._discountsAmountAppliedForExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._exchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getBaseExchangeRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getExchangeRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getExchangeRateDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getExchangeRateDiscountLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getGoldToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceForExchangeAm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getMainResourceAmountForGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getResourceAmountToExchangeForGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._isExchangeRateDiscountAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._isExchangeRateDiscountLimited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.baseExchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.calculateResourceToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.discountsAmountAppliedForExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.exchangeRate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.exchangeRateDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.exchangeRateDiscountLimit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.getExchangeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.getGoldToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceForExchangeAm)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.getResourceAmountToExchangeForGold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goldAmount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.isExchangeRateDiscountAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.isExchangeRateDiscountLimited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getExchangeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate.getExchangeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getInfoItem", 
    "doAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem._getInfoItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action, resultType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._RestoreExchangeCreditsSubmitter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getResourceToExchange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._RestoreExchangeCreditsSubmitter._getResourceToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._RestoreExchangeCreditsSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInfoItem", 
    "doAction"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem._getInfoItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action, resultType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getInfoItem", 
    "doAction", 
    "price"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem._getInfoItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action, resultType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "itemTypeID", 
    "itemTypeName", 
    "userName"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductCreditsExchangeSubmitter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getResourceToExchange"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductCreditsExchangeSubmitter._getResourceToExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductCreditsExchangeSubmitter"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getInfoItem", 
    "doAction", 
    "price"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem._getInfoItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem.doAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action, resultType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "itemTypeID", 
    "itemTypeName", 
    "userName"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.itemTypeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getExchangeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate.getExchangeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate"
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.calculateMaxPossibleFreeXp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.getCurrentTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.getDiscountsRequiredForExchange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (discounts, goldExchangeAmount, currentTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.handleUserValuesInput

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.makeError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userMsg=, msgType=Error, auxData=, msgData=, msgPriority=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.itemTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.itemTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotInfoItem.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.DIALOGS.vehicleselldialog_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SlotExchangeItem.price (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsForSlotSubmitter - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsForSlotSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsForSlotSubmitter._getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.ColorSchemeManagerMeta.ColorSchemeManagerMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getColorGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._makeRGB (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._packRGB (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getIsColorBlind (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager.getRGBA (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._makeAdjustTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ColorSchemeManager._ColorSchemeManager__onAccountSettingsChange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.CONFIRM_EXCHANGE_DIALOG_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getMaxExchangeValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getCurrencyIconStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getRateToColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getCurrencyIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getExchangeRateItemsIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getNeedItemsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter._getCurrencyFormat (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getGoldToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getExchangeRateDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getResourceAmountToExchangeForGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.exchangeRate (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.exchangeRateDiscountLimit (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.exchangeRateDiscount (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.isExchangeRateDiscountAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._exchangeRate (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._discountsAmountAppliedForExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.baseExchangeRate (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.isExchangeRateDiscountLimited (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getMainResourceAmountForGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.calculateResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._isExchangeRateDiscountAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._isExchangeRateDiscountLimited (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.discountsAmountAppliedForExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getExchangeRateDiscountLimit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.getGoldToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getBaseExchangeRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.getResourceAmountToExchangeForGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate.getExchangeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._calculateResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate._getExchangeRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsForSlotMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsWebProductMeta._getItemIconType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.TEXT_MANAGER_STYLES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeDiscountType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeDiscountType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeDiscountType._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemModalMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemModalMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemModalMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._MultipleExchangeItem._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GoldToCreditsExchanger._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsMultiItemsMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ICON_TEXT_FRAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.status (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.isAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IWalletController.isSyncing (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta._ExchangeCreditsSingleItemMeta__checkInventory (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.itemTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.itemTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._SingleExchangeItem.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.I18nConfirmDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductCreditsExchangeSubmitter - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductCreditsExchangeSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductCreditsExchangeSubmitter._getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.InfoItemBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.itemTypeName (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.itemTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductInfoItem.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate.getExchangeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber._onStatsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubscriber.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._RestoreExchangeCreditsSubmitter - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeCreditsSubmitter (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._RestoreExchangeCreditsSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._RestoreExchangeCreditsSubmitter._getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.getVehXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.getVehTotalXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.UnlockStats.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeRate (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._GoldToCreditsExchangeRate.getExchangeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.I18nConfirmDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getGoldToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getTypeCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getRGB (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._makeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getItemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getExchangeProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getItemIconType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getGoldToExchangeTxt (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.calculateResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.discountsAmountAppliedForExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._onStatsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._isEnoughGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getSubmitter (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getExchangeBlockData (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getResourceAmountToExchangeForGold (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._needItemsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.getExchangeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta._getResourceToExchangeTxt (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.count (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.itemCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem.infoItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._WebProductExchangeItem.price (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeXpMeta._ExchangeXpMeta__checkUnlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.currencyIconStr (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.exchangeRateItemsIcon (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getCurrencyIconStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.colorScheme (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getMaxExchangeValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.currencyIconPath (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getRateToColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.itemCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getExchangeRateItemsIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.resourceToExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getCurrencyFormat (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.maxExchangeValue (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.currencyFormat (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getNeedItemsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase._getCurrencyIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.infoItem (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.needItemsType (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase.rateToColorScheme (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RestoreExchangeCreditsMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.ExchangeCreditsSingleItemMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RestoreExchangeCreditsMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta.RestoreExchangeCreditsMeta._getSubmitterType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeSubmitterBase (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._XpTranslationExchangeRate (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getMaxExchangeValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getCurrencyIconStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getInfoItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getResourceToExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getRateToColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getCurrencyIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getColorScheme (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getExchangeRateItemsIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getNeedItemsType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ExchangeDialogMeta._ExchangeXpSubmitter._getCurrencyFormat (Runtime class dictionary)