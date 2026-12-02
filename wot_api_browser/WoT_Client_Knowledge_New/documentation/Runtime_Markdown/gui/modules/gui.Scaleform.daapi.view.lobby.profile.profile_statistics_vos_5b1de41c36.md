# gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos
- **Objects:** 181
- **Updated:** 2026-12-02 11:01:46

## Objects

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/profile/profile_statistics_vos.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 56, 
  "attribute_names": [
    "BATTLE_ROYALE_STATISTICS_LAYOUT", 
    "BaseDictStatisticsVO", 
    "DIALOGS", 
    "DSUtils", 
    "FALLOUT_STATISTICS_LAYOUT", 
    "GUI_NATIONS", 
    "ILobbyContext", 
    "MENU", 
    "PROFILE", 
    "PROFILE_DROPDOWN_KEYS", 
    "PUtils", 
    "Profile7x7StatisticsVO", 
    "ProfileAllStatisticsVO", 
    "ProfileDictStatisticsVO", 
    "ProfileEpicRandomStatisticsVO", 
    "ProfileFalloutStatisticsVO", 
    "ProfileFortStatisticsVO", 
    "ProfileGlobalMapStatisticsVO", 
    "ProfileHistoricalStatisticsVO", 
    "ProfileRanked10x10StatisticsVO", 
    "ProfileRankedStatisticsVO", 
    "ProfileStatisticsBattleRoyaleVO", 
    "R", 
    "STATISTICS_LAYOUT", 
    "StaticProfile7x7StatisticsVO", 
    "VEHICLE_TYPES_ORDER", 
    "_VOData", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatChartsData", 
    "getAvailableNationsNames", 
    "getChartsFullData", 
    "getDetailedStatisticsData", 
    "getFortAvgLoot", 
    "getNationIndex", 
    "getStatisticsVO", 
    "getVOMapping", 
    "getVehStatsByLevel", 
    "getVehStatsByNation", 
    "getVehStatsByTypes", 
    "i18n", 
    "layouts", 
    "namedtuple", 
    "nations", 
    "packAvgDmgLditItemData", 
    "packAvgXPLditItemData", 
    "setChartDataPercentages", 
    "style", 
    "viewitems"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO._getDetailedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO._getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS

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

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS.vehicleselldialog_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS"
}

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getDetailedDataObject", 
    "getStatistics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils.getDetailedDataObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils.getStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData, isCurrentUser, layout)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext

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

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU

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

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics, Missions and Objectives

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics, Vehicles

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 697, 
  "attribute_names": [
    "PROFILE_DROPDOWN_BATTLESTYPE", 
    "PROFILE_DROPDOWN_EXISTENCE", 
    "PROFILE_DROPDOWN_LABELS_ALL", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESOLO", 
    "PROFILE_DROPDOWN_LABELS_BATTLEROYALESQUAD", 
    "PROFILE_DROPDOWN_LABELS_CLAN", 
    "PROFILE_DROPDOWN_LABELS_COMP7", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_DRAGON", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_GRIFFIN", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_MANTICORE", 
    "PROFILE_DROPDOWN_LABELS_COMP7_ARCHIVE_PEGASUS", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_1", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_2", 
    "PROFILE_DROPDOWN_LABELS_COMP7_SEASON_3", 
    "PROFILE_DROPDOWN_LABELS_ENUM", 
    "PROFILE_DROPDOWN_LABELS_EPICRANDOM", 
    "PROFILE_DROPDOWN_LABELS_FALLOUT", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_BATTLES", 
    "PROFILE_DROPDOWN_LABELS_FORTIFICATIONS_SORTIES", 
    "PROFILE_DROPDOWN_LABELS_HISTORICAL", 
    "PROFILE_DROPDOWN_LABELS_RANDOM", 
    "PROFILE_DROPDOWN_LABELS_RANKED", 
    "PROFILE_DROPDOWN_LABELS_RANKED_10X10", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM", 
    "PROFILE_DROPDOWN_LABELS_STATICTEAM_SEASON", 
    "PROFILE_DROPDOWN_LABELS_TEAM", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ACHIEVEMENTSCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ARMORUSING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_ASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_COMP7_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTOTHER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGASSISTEDSTUNDAMAGE_SHORTSELF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDESTROYEDVEHICLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDETECTEDENEMIES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGDMG_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGEX_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGHEALTHREPAIR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPOICAPTURED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGPRESTIGEPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGRECEIVEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGROLESKILLUSED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_COMP7_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGSTUNNUMBER_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_AVGVICTORYPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGELEVEL_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVERAGERANK_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRAVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRBATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRMAXFRAGS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_BRWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CAPTUREPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_CLAN_SUMMARYDAMAGECOEFFICIENT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DAMAGECOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DESTROYCOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_ARMORUSING", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_ARMORUSING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_ARMORUSING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDESTROYEDVEHICLES_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGDMG_SHORT_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGRECEIVEDDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGRECEIVEDDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_AVGRECEIVEDDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_BATTLESCOUNT", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_BATTLESCOUNT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_BATTLESCOUNT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DAMAGECOEFF_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_DESTROYCOEFF_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_HITS", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_HITS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_HITS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDAMAGE_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_MAXDESTROYED_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_WINS", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_WINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DIF_FALLOUT_WINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_DROPPEDCAPTUREPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_DROPPEDCAPTUREPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_DROPPEDCAPTUREPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSABSORBED", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSABSORBED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSABSORBED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSDELIVERED", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSDELIVERED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FLAGSDELIVERED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLESWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLESWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_ATTACKS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_ATTACKS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_DEFENCES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTBATTLES_DEFENCES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_AVGRESOURCES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_AVGRESOURCES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_TOTALRESOURCES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIES_TOTALRESOURCES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIEWINS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORTSORTIEWINS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLES", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLESWINSEFFICIENCY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLESWINSEFFICIENCY_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLESWINSEFFICIENCY_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_BATTLES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_LOOTING_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_LOOTING_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_RESOURCE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_RESOURCE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIE", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIEWINSEFFICIENCY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIEWINSEFFICIENCY_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIEWINSEFFICIENCY_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_FORT_SORTIE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_HITS", 
    "PROFILE_PARAMS_TOOLTIP_HITS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_HITS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_KDR", 
    "PROFILE_PARAMS_TOOLTIP_KDR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_KDR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERY", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERYDISABLED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERYDISABLED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERY_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MARKOFMASTERY_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDAMAGE_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXDESTROYED_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEQUIPMENTDAMAGEDEALT_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXPDISABLED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXPDISABLED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXEXP_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_VEHICLE", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXHEALTHREPAIR_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_VEHICLE_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXPRESTIGEPOINTS_VEHICLE_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXVICTORYPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_MAXVICTORYPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXVICTORYPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINPOINTS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINPOINTS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINSERIES", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINSERIES_BODY", 
    "PROFILE_PARAMS_TOOLTIP_MAXWINSERIES_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_POICAPTURED", 
    "PROFILE_PARAMS_TOOLTIP_POICAPTURED_BODY", 
    "PROFILE_PARAMS_TOOLTIP_POICAPTURED_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGFRAGS", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGFRAGS_BODY", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGFRAGS_HEADER", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGPOINTS", 
    "PROFILE_PARAMS_TOOLTIP_RANKED_AVGPOINTS_BODY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.get_ranked_season_lbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.profile_dropdown_labels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE_DROPDOWN_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ALL", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "CLAN", 
    "COMP7", 
    "COMPANY", 
    "EPIC_RANDOM", 
    "EQUIPMENT", 
    "FALLOUT", 
    "FORTIFICATIONS", 
    "FORTIFICATIONS_BATTLES", 
    "FORTIFICATIONS_SORTIES", 
    "HISTORICAL", 
    "RANKED", 
    "RANKED_10X10", 
    "STATICTEAM", 
    "STATICTEAM_SEASON", 
    "TEAM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "PERCENT_SYMBOL", 
    "UNAVAILABLE_SYMBOL", 
    "UNAVAILABLE_VALUE", 
    "VIEW_TYPE_CHARTS", 
    "VIEW_TYPE_TABLE", 
    "VIEW_TYPE_TABLES", 
    "createToolTipData", 
    "formatEfficiency", 
    "formatFloatPercent", 
    "getAvailableValueStr", 
    "getAvgDamageBlockedValue", 
    "getEfficiencyPercent", 
    "getFormattedWinsEfficiency", 
    "getIconPath", 
    "getLabelDataObject", 
    "getLabelViewTypeDataObject", 
    "getRecordTooltipDataByVehicle", 
    "getTotalBattlesHeaderParam", 
    "getValueOrUnavailable", 
    "getVehicleRecordTooltipData", 
    "itemsCache", 
    "packLditItemData", 
    "packProfileCommonInfo", 
    "packProfileDossierInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.createToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bodyParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (coeff2, valueReceiveFunction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatFloatPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvailableValueStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvgDamageBlockedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getEfficiencyPercent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getFormattedWinsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelViewTypeDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, data, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getRecordTooltipDataByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getTotalBattlesHeaderParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData, description, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getValueOrUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getVehicleRecordTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, getValueMethod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packLditItemData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileCommonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileDossierInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO._getDetailedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO._getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText", 
    "_getListOfUniqueVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getDetailedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getListOfUniqueVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderText", 
    "_getListOfUniqueVehicles"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO._getDetailedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO._getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO._getListOfUniqueVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ProfileFalloutStatisticsVO__packAvgDmgData", 
    "_ProfileFalloutStatisticsVO__packAvgVictoryPointsData", 
    "_ProfileFalloutStatisticsVO__packKDR", 
    "_ProfileFalloutStatisticsVO__packMaxVictoryPoints", 
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packAvgDmgData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avgDmg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packAvgVictoryPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avgVictoryPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packKDR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kdr, kills, consumablesKills, deaths)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packMaxVictoryPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, maxVictoryPoints)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._getDetailedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText", 
    "lobbyContext"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO._getDetailedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO._getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO._getDetailedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO._getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO._getDetailedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO._getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRanked10x10StatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRanked10x10StatisticsVO._getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRanked10x10StatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO._getDetailedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO._getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ProfileStatisticsBattleRoyaleVO__packAverageDamageDealt", 
    "_ProfileStatisticsBattleRoyaleVO__packAverageXP", 
    "_ProfileStatisticsBattleRoyaleVO__packAvgPosition", 
    "_ProfileStatisticsBattleRoyaleVO__packBattleCount", 
    "_ProfileStatisticsBattleRoyaleVO__packWins", 
    "_getChartsFullData", 
    "_getDetailedData", 
    "_getHeaderData", 
    "_getHeaderText", 
    "_getVehStatsByNation", 
    "_getVehStatsByPlace", 
    "_getVehStatsByType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packAverageDamageDealt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packAverageXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packAvgPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packBattleCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packWins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getChartsFullData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getDetailedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getHeaderData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getHeaderText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getVehStatsByNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getVehStatsByPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getVehStatsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesStats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.R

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

**Additional Topics:** Statistics and Analytics, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.StaticProfile7x7StatisticsVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getDetailedData"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.StaticProfile7x7StatisticsVO._getDetailedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.StaticProfile7x7StatisticsVO"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_VOData(clazz, params)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "clazz", 
    "params"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _VOData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _VOData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData.clazz

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData.params

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.formatChartsData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getAvailableNationsNames

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getChartsFullData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getDetailedStatisticsData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getFortAvgLoot

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (targetData, totalLootValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getNationIndex

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationOrderIndex)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getStatisticsVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battlesType, targetData, accountDossier, isCurrentUser)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getVOMapping

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getVehStatsByLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battlesStats, levelDisabledTooltip)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getVehStatsByNation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battlesStats)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.getVehStatsByTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (battlesStats)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.packAvgDmgLditItemData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avgDmg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.packAvgXPLditItemData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (avgExp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.setChartDataPercentages

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (chartData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics

## Relationships

- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRanked10x10StatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRanked10x10StatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRanked10x10StatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileRankedStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DIALOGS.vehicleselldialog_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils.getStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.DSUtils.getDetailedDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileGlobalMapStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos - **IMPORTS** -> dossiers2.ui.layouts (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.StaticProfile7x7StatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.StaticProfile7x7StatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.StaticProfile7x7StatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData.clazz (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos._VOData.params (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos - **IMPORTS** -> gui.battle_results.components.style (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE_DROPDOWN_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packMaxVictoryPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packAvgVictoryPointsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packAvgDmgData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._ProfileFalloutStatisticsVO__packKDR (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFalloutStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileDossierInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getRecordTooltipDataByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatFloatPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.createToolTipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getTotalBattlesHeaderParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelViewTypeDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packLditItemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getVehicleRecordTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getEfficiencyPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvgDamageBlockedValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.packProfileCommonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getAvailableValueStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.formatEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getFormattedWinsEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getLabelDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PUtils.getValueOrUnavailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getListOfUniqueVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileAllStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO._getListOfUniqueVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileEpicRandomStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.Profile7x7StatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getVehStatsByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packAvgPosition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getChartsFullData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getVehStatsByNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packBattleCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packAverageXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packWins (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._ProfileStatisticsBattleRoyaleVO__packAverageDamageDealt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileStatisticsBattleRoyaleVO._getVehStatsByPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.profile_dropdown_labels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.PROFILE.get_ranked_season_lbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileFortStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.BaseDictStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO - **INHERITS** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileDictStatisticsVO (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO._getHeaderText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO._getHeaderData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ProfileHistoricalStatisticsVO._getDetailedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.profile.profile_statistics_vos.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)