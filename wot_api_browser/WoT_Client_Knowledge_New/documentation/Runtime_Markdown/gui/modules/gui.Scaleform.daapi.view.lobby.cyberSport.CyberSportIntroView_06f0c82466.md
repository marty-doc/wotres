# gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView
- **Objects:** 93
- **Updated:** 2026-12-02 11:01:15

## Objects

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/cyberSport/CyberSportIntroView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "CSVehicleSelectEvent", 
    "CYBERSPORT", 
    "CYBER_SPORT_ALIASES", 
    "CyberSportIntroMeta", 
    "CyberSportIntroView", 
    "EVENT_BUS_SCOPE", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "SELECTED_INTRO_VEHICLES_FIELD", 
    "SFViewLoadParams", 
    "TOOLTIPS", 
    "_ACCEPTED_VEH_TYPES", 
    "_IntroViewVO", 
    "_VCN", 
    "_ms", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_clientUpdateManager", 
    "getValidVehicleCDForNationChange", 
    "iterVehTypeCDsInNationGroup", 
    "makeIntroVehicleVO", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CACHE_SYNC_REASON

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

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CSVehicleSelectEvent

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

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CYBERSPORT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 235, 
  "attribute_names": [
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_NOTSELECTED", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_NOTVALID", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_DESCRIPTION_VALID", 
    "BUTTON_CHOOSEVEHICLES_INFO_TOOLTIP_TITLE", 
    "BUTTON_CHOOSEVEHICLES_SELECTED", 
    "BUTTON_MEDALLION_ADDSLOTSETTINGS", 
    "BUTTON_MEDALLION_AVAILABLEQUANTITY", 
    "BUTTON_MEDALLION_CHOOSEVEHICLE", 
    "CSANIMATION_APPLYBTN_LABEL", 
    "CSANIMATION_DESCRIPTION", 
    "CSANIMATION_HEADER", 
    "INTROVIEW_LEFTBLOCK_BTNLABEL", 
    "INTROVIEW_LEFTBLOCK_DESCR", 
    "INTROVIEW_LEFTBLOCK_HEADER", 
    "INTROVIEW_RIGHTBLOCK_BTNLABEL", 
    "INTROVIEW_RIGHTBLOCK_DESCR", 
    "INTROVIEW_RIGHTBLOCK_HEADER", 
    "INVITESANDREQUESTSWINDOW_ACCEPTED", 
    "INVITESANDREQUESTSWINDOW_CANCELLED", 
    "INVITESANDREQUESTSWINDOW_OFFICERDESCRIPTION", 
    "INVITESANDREQUESTSWINDOW_ONLYINVITESCHECKBOX", 
    "INVITESANDREQUESTSWINDOW_OWNERDESCRIPTION", 
    "INVITESANDREQUESTSWINDOW_PLAYERNAME", 
    "INVITESANDREQUESTSWINDOW_REJECTED", 
    "INVITESANDREQUESTSWINDOW_STATUS", 
    "INVITESANDREQUESTSWINDOW_TITLE", 
    "INVITESANDREQUESTSWINDOW_WINDOWTITLE", 
    "RALLYINFO_PROFILEBTN_LABEL", 
    "RESPAWN_CHATHEADER", 
    "RESPAWN_ENEMYTEAMSTATUS_HEADER", 
    "RESPAWN_ENEMYTEAMSTATUS_NOTREADY", 
    "RESPAWN_ENEMYTEAMSTATUS_READY", 
    "RESPAWN_FIGHT_LABEL", 
    "RESPAWN_FIGHT_STATUS_COMMANDER", 
    "RESPAWN_FIGHT_STATUS_PRIVATE", 
    "RESPAWN_STATUS_INFO", 
    "RESPAWN_STATUS_READY", 
    "RESPAWN_STATUS_WARNING", 
    "RESPAWN_TEAM_POINTS", 
    "RESPAWN_TEAM_TEAMMEMBERS", 
    "RESPAWN_TEAM_TEAMVEHICLESSTUB", 
    "SELECTEDFORMATION_JOINUNITSECTION_HEADER", 
    "SQUADWINDOW_WAITINGFORBATTLE", 
    "STATICFORMATIONSTATSVIEW_SEASONFILTER", 
    "TEXTLOADING_LOADING", 
    "UNITVIEW_HEADER", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CANCELLBL", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_CTXSECONDS", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_HEADERTEXT", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_MAINTEXT", 
    "WINDOW_AUTOSEARCH_CONFIRMATION_SUBMITLLBL", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_CANCELLBL", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_HEADERTEXT", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_MAINTEXT", 
    "WINDOW_AUTOSEARCH_ERRORSTATE_SUBMITLLBL", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CANCELLBL", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CTXMESSAGE", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_CXTDNMMESSAGE", 
    "WINDOW_AUTOSEARCH_SEARCHCOMMAND_MAINTEXT", 
    "WINDOW_AUTOSEARCH_SEARCHENEMYRESPAWN_MAINTEXT", 
    "WINDOW_AUTOSEARCH_SEARCHENEMY_MAINTEXT", 
    "WINDOW_AUTOSEARCH_WAITINGPLAYERS_MAINTEXT", 
    "WINDOW_BACKBTNLBL", 
    "WINDOW_INTRO_AUTO_BTN", 
    "WINDOW_INTRO_AUTO_BTNLBL", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_DESCRIPTION_DISABLED", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_DESCRIPTION_ENABLED", 
    "WINDOW_INTRO_AUTO_BTN_TOOLTIP_TITLE", 
    "WINDOW_INTRO_AUTO_DESCRIPTION", 
    "WINDOW_INTRO_AUTO_TITLE", 
    "WINDOW_INTRO_AUTO_VEHICLELBL", 
    "WINDOW_INTRO_CREATE_BTN_ADDPLAYERS", 
    "WINDOW_INTRO_CREATE_BTN_ASSEMBLETEAM", 
    "WINDOW_INTRO_CREATE_BTN_JOINTEAM", 
    "WINDOW_INTRO_CREATE_BTN_LOOK", 
    "WINDOW_INTRO_CREATE_BTN_PRIVATE_SEESTAFF", 
    "WINDOW_INTRO_DESCRIPTION", 
    "WINDOW_INTRO_SEARCH_BTN", 
    "WINDOW_INTRO_SEARCH_DESCRIPTION", 
    "WINDOW_INTRO_SEARCH_TITLE", 
    "WINDOW_INTRO_TEAM_DESCRIPTION_CREATEBATTLEROOM", 
    "WINDOW_INTRO_TITLE", 
    "WINDOW_INTRO_UNAVAILABLEWAITING", 
    "WINDOW_ROSTERSLOTSETTINGS_BOTTOMRESULT", 
    "WINDOW_ROSTERSLOTSETTINGS_TABBTNLBL_RANGE", 
    "WINDOW_ROSTERSLOTSETTINGS_TABBTNLBL_VEHICLE", 
    "WINDOW_ROSTERSLOTSETTINGS_TITLE", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_CANCELBTN", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_HEADERTEXT", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_NATIONFIELDSET", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_SUBMITBTN", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_VEHICLELEVEL", 
    "WINDOW_ROSTERSLOTSETTINGS_VEHICLETAB_VEHICLETYPE", 
    "WINDOW_STATICRALLYINFO_CANCELBTNLABEL", 
    "WINDOW_STATICRALLYINFO_JOINBTNLABEL", 
    "WINDOW_STATICRALLYINFO_JOININFO_ALREADYJOINED", 
    "WINDOW_STATICRALLYINFO_JOININFO_APPLICATIONCOOLDOWN", 
    "WINDOW_STATICRALLYINFO_JOININFO_INPROCESS", 
    "WINDOW_STATICRALLYINFO_JOININFO_INPROCESSOTHER", 
    "WINDOW_STATICRALLYINFO_JOININFO_JOIN", 
    "WINDOW_STATICRALLYINFO_LADDERINFO", 
    "WINDOW_STATICRALLYINFO_NOAWARDS", 
    "WINDOW_STATICRALLYINFO_NORALLYSELECTED", 
    "WINDOW_STATICRALLYINFO_STATICRALLY_STATSWINSPERCENT", 
    "WINDOW_STATICRALLYINFO_STATSBATTLESCOUNT", 
    "WINDOW_TITLE", 
    "WINDOW_UNITLISTVIEW_CREATE_BTN", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_COMMON", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_LEGIONARY", 
    "WINDOW_UNITLISTVIEW_ENTERBTN_MEMBER", 
    "WINDOW_UNITLISTVIEW_ENTERTEXT_LEGIONARY", 
    "WINDOW_UNITLISTVIEW_ENTERTEXT_MEMBER", 
    "WINDOW_UNITLISTVIEW_FOUNDTEAMSDESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOITEMS", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_BTN", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_DESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOSEARCHRESULTS_HEADER", 
    "WINDOW_UNITLISTVIEW_NOTEAMS_DESCRIPTION", 
    "WINDOW_UNITLISTVIEW_NOTEAMS_HEADER", 
    "WINDOW_UNITLISTVIEW_NOUNITSELECTED", 
    "WINDOW_UNITLISTVIEW_REFRESHLIST", 
    "WINDOW_UNITLISTVIEW_RENDERER_NEXT", 
    "WINDOW_UNITLISTVIEW_RENDERER_PREVIOUS", 
    "WINDOW_UNITLISTVIEW_RENDERER_REQUIREDVEHICLES", 
    "WINDOW_UNITLISTVIEW_RENDERER_SHOWMORE", 
    "WINDOW_UNITLISTVIEW_SELECTEDTEAM", 
    "WINDOW_UNITLISTVIEW_SORT_LABEL", 
    "WINDOW_UNITLISTVIEW_TEAM", 
    "WINDOW_UNITLISTVIEW_TEAMDESCRIPTION", 
    "WINDOW_UNITLISTVIEW_TITLE", 
    "WINDOW_UNITLISTVIEW_VEHICLES", 
    "WINDOW_UNIT_APPLYSLOTSSETTINGS", 
    "WINDOW_UNIT_AUTORECRUIT", 
    "WINDOW_UNIT_CANCELSLOTSETTINGS", 
    "WINDOW_UNIT_CANDIDATES", 
    "WINDOW_UNIT_CANDIDATES_LEGIONARIES", 
    "WINDOW_UNIT_CANDIDATES_TEAM", 
    "WINDOW_UNIT_CHAT", 
    "WINDOW_UNIT_CLOSEROOM", 
    "WINDOW_UNIT_DESCRIPTION", 
    "WINDOW_UNIT_DESCRIPTIONDEFAULT", 
    "WINDOW_UNIT_FIGHT", 
    "WINDOW_UNIT_INVITEFRIEND", 
    "WINDOW_UNIT_LEAVE", 
    "WINDOW_UNIT_LOCKSLOT", 
    "WINDOW_UNIT_MESSAGE_CANDIDATE", 
    "WINDOW_UNIT_MESSAGE_CURFEW", 
    "WINDOW_UNIT_MESSAGE_FALLOUTGROUPNOTREADY", 
    "WINDOW_UNIT_MESSAGE_FALLOUTLEVEL", 
    "WINDOW_UNIT_MESSAGE_FALLOUTMIN_LEVELRANGE", 
    "WINDOW_UNIT_MESSAGE_FALLOUTMIN_REQUIREDLEVEL", 
    "WINDOW_UNIT_MESSAGE_FORTIFICATIONNOTAVAILABLE", 
    "WINDOW_UNIT_MESSAGE_GETNOTREADY", 
    "WINDOW_UNIT_MESSAGE_GETREADY", 
    "WINDOW_UNIT_MESSAGE_HAS_FROZEN_VEHICLES", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERY", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERYBATTLE", 
    "WINDOW_UNIT_MESSAGE_INACTIVEPERIPHERYSORTIE", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_6", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_6_7", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_7", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_ENUM", 
    "WINDOW_UNIT_MESSAGE_INVALIDLEVELERROR_UNRESOLVED", 
    "WINDOW_UNIT_MESSAGE_IN_PLAYERS_MATCHING", 
    "WINDOW_UNIT_MESSAGE_LEVEL", 
    "WINDOW_UNIT_MESSAGE_MAINTENANCE", 
    "WINDOW_UNIT_MESSAGE_MINSLOTS", 
    "WINDOW_UNIT_MESSAGE_PLAY_LIMITS_IS_ACTIVE", 
    "WINDOW_UNIT_MESSAGE_PREVIEWVEHICLEISPRESENT", 
    "WINDOW_UNIT_MESSAGE_READY", 
    "WINDOW_UNIT_MESSAGE_SQUADINBATTLE", 
    "WINDOW_UNIT_MESSAGE_TAKESLOTINROSTER", 
    "WINDOW_UNIT_MESSAGE_UNITISFULL", 
    "WINDOW_UNIT_MESSAGE_UNITISLOCKED", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_BROKEN", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_CREWNOTFULL", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_ISINBATTLE", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_NOTENOUGHVEHICLES", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_RENTISOVER", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_ROTATIONGROUPLOCKED", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_WRONGMODE", 
    "WINDOW_UNIT_MESSAGE_VEHICLEINNOTREADY_WRONGUNITDATA", 
    "WINDOW_UNIT_MESSAGE_VEHICLENOTSELECTED", 
    "WINDOW_UNIT_MESSAGE_VEHICLENOTVALID", 
    "WINDOW_UNIT_MESSAGE_VEHICLENOTVALIDFOREVENT", 
    "WINDOW_UNIT_MESSAGE_WAITCOMMANDER", 
    "WINDOW_UNIT_MESSAGE_WAITING", 
    "WINDOW_UNIT_NOTREADY", 
    "WINDOW_UNIT_OPENROOM", 
    "WINDOW_UNIT_RANGEVALUE", 
    "WINDOW_UNIT_READY", 
    "WINDOW_UNIT_ROSTERSETTINGSVIEW_OR", 
    "WINDOW_UNIT_SLOTHEADERTEXT", 
    "WINDOW_UNIT_SLOTSECONDTEXT", 
    "WINDOW_UNIT_SLOT_BATTLEROYALE", 
    "WINDOW_UNIT_SLOT_EMPTYSLOT", 
    "WINDOW_UNIT_SLOT_FREEZED", 
    "WINDOW_UNIT_SLOT_LOCKED", 
    "WINDOW_UNIT_SLOT_NOTALLOWED", 
    "WINDOW_UNIT_SLOT_NOTAVAILABLE", 
    "WINDOW_UNIT_SLOT_REQUIRED", 
    "WINDOW_UNIT_SLOT_TAKEPLACE", 
    "WINDOW_UNIT_TEAM", 
    "WINDOW_UNIT_TEAMMEMBERS", 
    "WINDOW_UNIT_TEAMPOINTS", 
    "WINDOW_UNIT_TEAMVEHICLES", 
    "WINDOW_UNIT_TEAMVEHICLESLBL", 
    "WINDOW_UNIT_TEAMVEHICLESSTUB", 
    "WINDOW_UNIT_UNITLISTVIEW_CAPTAIN", 
    "WINDOW_UNIT_UNITLISTVIEW_CLUBNAME", 
    "WINDOW_UNIT_UNITLISTVIEW_COMMANDER", 
    "WINDOW_UNIT_UNITLISTVIEW_DESCRIPTION", 
    "WINDOW_UNIT_UNITLISTVIEW_PAGINATIONDOWN", 
    "WINDOW_UNIT_UNITLISTVIEW_PAGINATIONUP", 
    "WINDOW_UNIT_UNITLISTVIEW_PLAYERS", 
    "WINDOW_UNIT_UNITNAME", 
    "WINDOW_UNIT_UNLOCKSLOT", 
    "WINDOW_VEHICLESELECTOR_BUTTONS_CANCEL", 
    "WINDOW_VEHICLESELECTOR_BUTTONS_SELECT", 
    "WINDOW_VEHICLESELECTOR_FILTERS_ALL", 
    "WINDOW_VEHICLESELECTOR_FILTERS_ALLLEVELS", 
    "WINDOW_VEHICLESELECTOR_FILTERS_LEVEL", 
    "WINDOW_VEHICLESELECTOR_FILTERS_MATCHES", 
    "WINDOW_VEHICLESELECTOR_INFO_INTRO", 
    "WINDOW_VEHICLESELECTOR_INFO_RESPAWN", 
    "WINDOW_VEHICLESELECTOR_INFO_SEARCH", 
    "WINDOW_VEHICLESELECTOR_INFO_UNIT", 
    "WINDOW_VEHICLESELECTOR_TITLE", 
    "window_unit_message_invalidlevelerror"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CYBERSPORT.window_unit_message_invalidlevelerror

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CYBERSPORT"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CYBER_SPORT_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "AUTO_SEARCH_COMMANDS_STATE", 
    "AUTO_SEARCH_CONFIRMATION_STATE", 
    "AUTO_SEARCH_ENEMY_RESPAWN_STATE", 
    "AUTO_SEARCH_ENEMY_STATE", 
    "AUTO_SEARCH_ERROR_STATE", 
    "AUTO_SEARCH_WAITING_PLAYERS_STATE", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_NONSTATIC", 
    "COMMNAD_DETAILS_LINKAGE_JOIN_TO_STATIC_AS_LEGIONARY", 
    "CYBER_SPORT_DIALOG_PY", 
    "CYBER_SPORT_DIALOG_UI", 
    "CYBER_SPORT_WINDOW_PY", 
    "CYBER_SPORT_WINDOW_UI", 
    "FLASH_ALIASES", 
    "INTRO_VIEW_PY", 
    "INTRO_VIEW_UI", 
    "PYTHON_ALIASES", 
    "PYTHON_STATICS_ALIASES", 
    "RANGE_ROSTER_SETTINGS_VIEW", 
    "ROSTER_FLAGS", 
    "ROSTER_LEVELS", 
    "ROSTER_LEVEL_SEPARATOR", 
    "ROSTER_SEPARATOR", 
    "ROSTER_SLOT_SETTINGS_WINDOW_PY", 
    "ROSTER_SLOT_SETTINGS_WINDOW_UI", 
    "ROSTER_TYPES", 
    "UNITS_LIST_VIEW_PY", 
    "UNITS_LIST_VIEW_UI", 
    "UNIT_VIEW_PY", 
    "UNIT_VIEW_UI", 
    "VEHICLE_SELECTOR_POPUP_PY", 
    "VEHICLE_SELECTOR_POPUP_UI", 
    "VEHICLE_SELECTOR_VIEW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_setNoVehiclesS", 
    "as_setSelectedVehicleS", 
    "as_setTextsS", 
    "requestVehicleSelection", 
    "showSelectorPopup", 
    "showStaticTeamStaff", 
    "startAutoMatching"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.BaseRallyIntroView.BaseRallyIntroView"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.as_setNoVehiclesS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warnTooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.as_setSelectedVehicleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.as_setTextsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.requestVehicleSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.showSelectorPopup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.showStaticTeamStaff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.startAutoMatching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_CyberSportIntroView__checkSelectedVehicles", 
    "_CyberSportIntroView__getSelectedVehicles", 
    "_CyberSportIntroView__onCacheResync", 
    "_CyberSportIntroView__setSelectedVehicle", 
    "_CyberSportIntroView__updateAutoSearchVehicle", 
    "_CyberSportIntroView__updateSelectedVehicles", 
    "_dispose", 
    "_populate", 
    "itemsCache", 
    "showSelectorPopup"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CyberSportIntroMeta.CyberSportIntroMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._CyberSportIntroView__checkSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._CyberSportIntroView__getSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._CyberSportIntroView__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._CyberSportIntroView__setSelectedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._CyberSportIntroView__updateAutoSearchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehsIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._CyberSportIntroView__updateSelectedVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView.showSelectorPopup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.SELECTED_INTRO_VEHICLES_FIELD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

selectedIntroVehicles

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.SFViewLoadParams"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS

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

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "fillDefault", 
    "getData", 
    "moveToTheUnitByCreateButton", 
    "needAddPlayers", 
    "showCreateButton"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO.fillDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO.getData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO.moveToTheUnitByCreateButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO.needAddPlayers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO.showCreateButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._VCN

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.getValidVehicleCDForNationChange

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.iterVehTypeCDsInNationGroup

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (requestVehTypeCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.makeIntroVehicleVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView - **INHERITS** -> gui.Scaleform.daapi.view.meta.CyberSportIntroMeta.CyberSportIntroMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._CyberSportIntroView__onCacheResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._CyberSportIntroView__checkSelectedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._CyberSportIntroView__updateAutoSearchVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._CyberSportIntroView__getSelectedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._CyberSportIntroView__setSelectedVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView._CyberSportIntroView__updateSelectedVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroView.showSelectorPopup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CSVehicleSelectEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyIntroView.BaseRallyIntroView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.requestVehicleSelection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.showStaticTeamStaff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.as_setTextsS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.as_setSelectedVehicleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.startAutoMatching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.as_setNoVehiclesS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CyberSportIntroMeta.showSelectorPopup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._VCN - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CYBERSPORT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CYBERSPORT - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CYBERSPORT.window_unit_message_invalidlevelerror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.CYBER_SPORT_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO.moveToTheUnitByCreateButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO.needAddPlayers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO.getData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO.fillDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportIntroView._IntroViewVO.showCreateButton (Runtime class dictionary)