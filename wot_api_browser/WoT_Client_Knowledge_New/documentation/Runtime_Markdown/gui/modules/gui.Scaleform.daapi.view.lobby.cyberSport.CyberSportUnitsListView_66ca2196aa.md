# gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView
- **Objects:** 164
- **Updated:** 2026-12-02 11:01:16

## Objects

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/cyberSport/CyberSportUnitsListView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CACHE_SYNC_REASON", 
    "CYBERSPORT", 
    "CYBER_SPORT_ALIASES", 
    "CooldownHelper", 
    "CyberSportUnitsListMeta", 
    "CyberSportUnitsListView", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "ManualSearchDataProvider", 
    "REQUEST_TYPE", 
    "RES_ICONS", 
    "UNIT_BROWSER_TYPE", 
    "absolute_import", 
    "dependency", 
    "events", 
    "int2roman", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CACHE_SYNC_REASON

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

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CYBERSPORT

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

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CYBERSPORT.window_unit_message_invalidlevelerror

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CYBERSPORT"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CYBER_SPORT_ALIASES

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

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_cancelCallback", 
    "_checkCooldowns", 
    "_handleSetCoolDown", 
    "_loadCallback", 
    "_onCooldownTimeLeft", 
    "isInCooldown", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper._cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper._checkCooldowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper._handleSetCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper._loadCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper._onCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "as_setDummyS", 
    "as_setDummyVisibleS", 
    "as_setHeaderS", 
    "as_updateNavigationBlockS", 
    "as_updateRallyIconS", 
    "filterVehicles", 
    "getTeamData", 
    "loadNext", 
    "loadPrevious", 
    "refreshTeams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.BaseRallyListView.BaseRallyListView"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.as_setDummyS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.as_setDummyVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.as_setHeaderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.as_updateNavigationBlockS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.as_updateRallyIconS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iconPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.filterVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.getTeamData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.loadNext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.loadPrevious

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.refreshTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_CyberSportUnitsListView__createHedader", 
    "_CyberSportUnitsListView__getColumnHeaders", 
    "_CyberSportUnitsListView__onUnitsListUpdated", 
    "_CyberSportUnitsListView__recenterList", 
    "_CyberSportUnitsListView__refreshData", 
    "_CyberSportUnitsListView__refreshDetails", 
    "_CyberSportUnitsListView__setDetails", 
    "_CyberSportUnitsListView__updateVehicleLabel", 
    "_CyberSportUnitsListView__updateView", 
    "_dispose", 
    "_doEnableNavButtons", 
    "_onCooldownHandle", 
    "_onUserActionReceived", 
    "_populate", 
    "getCoolDownRequests", 
    "getPyDataProvider", 
    "getRallyDetails", 
    "itemsCache", 
    "loadNext", 
    "loadPrevious", 
    "onPrbEntitySwitching", 
    "refreshTeams"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CyberSportUnitsListMeta.CyberSportUnitsListMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__createHedader

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__getColumnHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__onUnitsListUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedID, isFullUpdate, isReqInCoolDown, units)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__recenterList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__refreshData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__refreshDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__setDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__updateVehicleLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__updateView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._doEnableNavButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._onCooldownHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInCooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.getCoolDownRequests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.getPyDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.getRallyDetails

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.loadNext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.loadPrevious

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.refreshTeams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "buildList", 
    "getVO", 
    "lobbyContext", 
    "prbEntity", 
    "updateList", 
    "updateListItem", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider.getVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider.updateList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider.updateListItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.REQUEST_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ACCEPT_SEARCH", 
    "ASSIGN", 
    "AUTO_SEARCH", 
    "BATTLE_QUEUE", 
    "CHANGE_ARENA_GUI", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_FUN_SUB_MODE", 
    "CHANGE_OPENED", 
    "CHANGE_SETTINGS", 
    "CHANGE_UNIT_STATE", 
    "CHANGE_USER_STATUS", 
    "CLOSE_SLOT", 
    "CREATE", 
    "DECLINE_SEARCH", 
    "DEQUEUE", 
    "EPIC_SWAP_BETWEEN_TEAM", 
    "EPIC_SWAP_IN_TEAM", 
    "GET_ROSTER", 
    "GIVE_LEADERSHIP", 
    "JOIN", 
    "KICK", 
    "LEAVE", 
    "LOCK", 
    "MATCHMAKING_INFO", 
    "PREBATTLES_LIST", 
    "QUEUE", 
    "SEND_INVITE", 
    "SET_EQUIPMENT_COMMANDER", 
    "SET_PLAYER_STATE", 
    "SET_RESERVE", 
    "SET_ROSTERS_SLOTS", 
    "SET_SLOT_VEHICLES_FILTER", 
    "SET_SLOT_VEHICLE_TYPE_FILTER", 
    "SET_TEAM_STATE", 
    "SET_VEHICLE", 
    "SET_VEHICLE_LIST", 
    "STOP_PLAYERS_MATCHING", 
    "SWAP_TEAMS", 
    "UNASSIGN", 
    "UNITS_LIST", 
    "UNITS_NAV_LEFT", 
    "UNITS_NAV_RIGHT", 
    "UNITS_RECENTER", 
    "UNITS_REFRESH", 
    "UNSET_RESERVE", 
    "UPDATE_STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.UNIT_BROWSER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "ALL", 
    "NOT_RATED_UNITS"
  ], 
  "bases": []
}

### gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.BaseRallyListView.BaseRallyListView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.filterVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.loadPrevious (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.as_updateRallyIconS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.refreshTeams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.as_setHeaderS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.loadNext (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.as_updateNavigationBlockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.as_setDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.getTeamData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListMeta.as_setDummyVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **INHERITS** -> gui.Scaleform.daapi.view.meta.CyberSportUnitsListMeta.CyberSportUnitsListMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__refreshData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.getRallyDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.refreshTeams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__onUnitsListUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.loadNext (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__updateView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.getCoolDownRequests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__recenterList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.getPyDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__getColumnHeaders (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.loadPrevious (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__updateVehicleLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._doEnableNavButtons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__setDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._onCooldownHandle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__refreshDetails (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CyberSportUnitsListView._CyberSportUnitsListView__createHedader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CYBERSPORT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CYBERSPORT - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CYBERSPORT.window_unit_message_invalidlevelerror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.REQUEST_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider.updateListItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider.updateList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.ManualSearchDataProvider.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CYBER_SPORT_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper._loadCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper._checkCooldowns (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper._onCooldownTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper.isInCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper._cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CooldownHelper._handleSetCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.cyberSport.CyberSportUnitsListView - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)