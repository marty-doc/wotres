# gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta
- **Objects:** 114
- **Updated:** 2026-12-02 11:00:58

## Objects

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/dialogs/ConfirmModuleMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "ACTION_TOOLTIPS_TYPE", 
    "BuyModuleMeta", 
    "ConfirmModuleMeta", 
    "Currency", 
    "CurrencyCollection", 
    "DIALOGS", 
    "Event", 
    "IDialogMeta", 
    "LocalSellModuleMeta", 
    "MAX_ITEMS_FOR_OPERATION", 
    "MONEY_UNDEFINED", 
    "ModuleBuyer", 
    "ModuleSeller", 
    "Money", 
    "ScopeTemplates", 
    "SellModuleMeta", 
    "SystemMessages", 
    "absolute_import", 
    "adisp_process", 
    "events", 
    "g_clientUpdateManager", 
    "i18n", 
    "math", 
    "old_div", 
    "packActionTooltipData"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ACTION_TOOLTIPS_TYPE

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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_BuyModuleMeta__getMaxCount", 
    "_BuyModuleMeta__onStatsChanged", 
    "destroy", 
    "getActionVO", 
    "getActualPrices", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getMaxAvailableItemsCount", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta._BuyModuleMeta__getMaxCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta._BuyModuleMeta__onStatsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getActionVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getActualPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getDefaultPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getMaxAvailableItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "destroy", 
    "getActionVO", 
    "getActualPrices", 
    "getCancelButtonLabel", 
    "getCurrency", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getEventType", 
    "getMaxAvailableItemsCount", 
    "getSubmitButtonLabel", 
    "getTitle", 
    "getTypeCompDescr", 
    "getViewScopeType", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.IDialogMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getActionVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getActualPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getCancelButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getDefaultPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getMaxAvailableItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getSubmitButtonLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getTypeCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getViewScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, count, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency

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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "copy", 
    "get", 
    "items", 
    "iteritems", 
    "replace", 
    "replaceAll", 
    "toDict"
  ], 
  "bases": [
    "gui.shared.money.CurrencyCollection"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS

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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS.vehicleselldialog_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getEventType", 
    "getViewScopeType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta.getViewScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.LocalSellModuleMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getViewScopeType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.LocalSellModuleMeta.getViewScopeType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.LocalSellModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.MAX_ITEMS_FOR_OPERATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1000000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getItemCurrencyAndPrice", 
    "_getOpPrice", 
    "_getSysMsgType", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._getItemCurrencyAndPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._getOpPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._getSysMsgType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getOpPrice", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.module.ModuleTradeProcessor"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller._getOpPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money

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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._Money__convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, function, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._Money__getCurrenciesIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, values, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, formatter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.bpcoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.credits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.crystal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.equipCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.eventCoin

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.exchange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.extractMoneyDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getCurrency

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getPositive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getSetCurrencies

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getShortage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getSignValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.gold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.hasMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isCompound

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isCurrencyDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isDefined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.items

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.iterallitems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.iteritems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.makeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.makeFromMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, moneyTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.makeMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.replaceAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, values)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toAbs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toDictsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toMoneyTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toNonNegative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toSignDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "getActionVO", 
    "getActualPrices", 
    "getDefaultPrices", 
    "getDefaultValue", 
    "getMaxAvailableItemsCount", 
    "submit"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getActionVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getActualPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getDefaultPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getMaxAvailableItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, module)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.submit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_adisp_process__hideWaiting", 
    "_adisp_process__nextWaiting", 
    "_adisp_process__stepCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process._adisp_process__hideWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process._adisp_process__nextWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process._adisp_process__stepCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process"
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.old_div

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (a, b)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.packActionTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getDefaultPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta._BuyModuleMeta__onStatsChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getActualPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta._BuyModuleMeta__getMaxCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getActionVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.BuyModuleMeta.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ACTION_TOOLTIPS_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process._adisp_process__hideWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process._adisp_process__stepCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.adisp_process._adisp_process__nextWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.DIALOGS.vehicleselldialog_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller._getOpPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleSeller._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection - **INHERITS** -> gui.shared.money.CurrencyCollection (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.CurrencyCollection.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer - **INHERITS** -> gui.shared.gui_items.processors.module.ModuleTradeProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._getSysMsgType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._getItemCurrencyAndPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._getOpPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ModuleBuyer._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.IDialogMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.LocalSellModuleMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.LocalSellModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.LocalSellModuleMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.IDialogMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getTypeCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getDefaultValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getSubmitButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getCancelButtonLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getDefaultPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getEventType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getViewScopeType (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getActualPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta.getActionVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta - **IMPORTS** -> math (Runtime module namespace reference)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta - **INHERITS** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.ConfirmModuleMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getDefaultPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.submit (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getMaxAvailableItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getActualPrices (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getActionVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.dialogs.ConfirmModuleMeta.SellModuleMeta.getDefaultValue (Runtime class dictionary)