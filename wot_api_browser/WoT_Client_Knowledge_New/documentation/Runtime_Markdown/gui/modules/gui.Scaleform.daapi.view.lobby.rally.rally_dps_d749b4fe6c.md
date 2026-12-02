# gui.Scaleform.daapi.view.lobby.rally.rally_dps

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.rally.rally_dps
- **Objects:** 288
- **Updated:** 2026-12-02 11:01:49

## Objects

### gui.Scaleform.daapi.view.lobby.rally.rally_dps

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/rally/rally_dps.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BaseRallyListDataProvider", 
    "CYBERSPORT", 
    "CandidatesDataProvider", 
    "ClanBattleCandidatesDP", 
    "DAAPIDataProvider", 
    "FORTIFICATIONS", 
    "ILobbyContext", 
    "LOG_ERROR", 
    "ManualSearchDataProvider", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "RES_ICONS", 
    "SortieCandidatesDP", 
    "SortieCandidatesLegionariesDP", 
    "StaticFormationCandidatesDP", 
    "TOOLTIPS", 
    "UnitCandidatesSortKey", 
    "UsersStorage", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "i18n", 
    "icons", 
    "makeClanBattlePlayerVO", 
    "makePlayerVO", 
    "makeSortiePlayerVO", 
    "makeStaticFormationPlayerVO", 
    "makeUnitShortVO", 
    "prbEntityProperty", 
    "proto_getter", 
    "text_styles", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getItem", 
    "getRally", 
    "getVO", 
    "mapping", 
    "rebuildIndexes", 
    "rebuildList", 
    "requestUpdatedItemsHandler", 
    "selectedRallyIndex", 
    "updateItems", 
    "updateList"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.getRally

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.getVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.mapping

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.rebuildIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.rebuildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.requestUpdatedItemsHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.selectedRallyIndex

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.updateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.updateList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CYBERSPORT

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

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CYBERSPORT.window_unit_message_invalidlevelerror

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CYBERSPORT"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_buildData", 
    "_makePlayerVO", 
    "buildList", 
    "bwProto", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "hasCandidate", 
    "init", 
    "rebuild", 
    "setOnline", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider._buildData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, candidates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider._makePlayerVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, user, colorGetter, isPlayerSpeaking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, candidates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.hasCandidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, app, flashObject, candidates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.rebuild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, candidates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.setOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ClanBattleCandidatesDP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_makePlayerVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
  ]
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ClanBattleCandidatesDP._makePlayerVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, user, colorGetter, isPlayerSpeaking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ClanBattleCandidatesDP"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_dispose", 
    "buildList", 
    "clearItemWrapper", 
    "collection", 
    "emptyItem", 
    "lengthHandler", 
    "pyLength", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "refresh", 
    "requestItemAtHandler", 
    "requestItemRangeHandler", 
    "setItemWrapper"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.clearItemWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.lengthHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.pyLength

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.pyRequestItemAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.pyRequestItemRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.requestItemAtHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.requestItemRangeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.setItemWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, wrapper)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.FORTIFICATIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 134, 
  "attribute_names": [
    "BATTLEQUEUE_CLANPOSITION", 
    "BATTLEQUEUE_POSITION", 
    "BATTLEQUEUE_SEARCHENEMY", 
    "BATTLEQUEUE_WAITBATTLE", 
    "BATTLEQUEUE_YOURTEAM", 
    "CLANLISTWINDOW_TABLE_MEMBERNAME", 
    "CLANLISTWINDOW_TABLE_MONTHMINING", 
    "CLANLISTWINDOW_TABLE_ROLE", 
    "CLANLISTWINDOW_TABLE_WEEKMINING", 
    "DISCONNECTED_WARNING", 
    "DISCONNECTED_WARNINGDESCRIPTIONCENTERUNAVAILABLE", 
    "DISCONNECTED_WARNINGDESCRIPTIONROAMING", 
    "FORTBATTLEROOM_LISTHEADER_CLANPLAYERS", 
    "FORTBATTLEROOM_LISTHEADER_LEGIONARIESPLAYERS", 
    "FORTVEHPOPOVER_BTNSAVE", 
    "INSPIRE_INSPIRED", 
    "INSPIRE_INSPIRING", 
    "MAINWINDOW_MAINTENANCE_BODY", 
    "MAINWINDOW_MAINTENANCE_BUTTON", 
    "MAINWINDOW_MAINTENANCE_HEADER", 
    "ORDERS_ADDITIONAL_BRIEFING_2_0", 
    "ORDERS_COMBAT_PAYMENTS_2_0", 
    "ORDERS_MILITARY_EXERCISES_2_0", 
    "ORDERS_TACTICAL_TRAINING_2_0", 
    "RESERVES_TOOLTIP_ADDITIONALAPPLYEFFECT", 
    "RESERVES_TOOLTIP_APPLYDESCRIPTION_ARTILLERYSUPPORT", 
    "RESERVES_TOOLTIP_APPLYDESCRIPTION_INSPIRE", 
    "RESERVES_TOOLTIP_DISABLEDINBATTLE", 
    "RESERVES_TOOLTIP_DISABLEDREQUISITION", 
    "RESERVES_TOOLTIP_EMPTY", 
    "RESERVES_TOOLTIP_INSTORAGE", 
    "RESERVES_TOOLTIP_LEVEL", 
    "RESERVES_TOOLTIP_MAINAPPLYEFFECT", 
    "RESERVES_TOOLTIP_READYTOSELECT", 
    "RESERVES_TOOLTIP_SELECTED", 
    "RESERVES_TOOLTIP_WITHOUTPERMISSION", 
    "RESERVES_TOOLTIP_WITHPERMISSION", 
    "ROSTERINTROWINDOW_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLESOON", 
    "ROSTERINTROWINDOW_INTROVIEW_FORTBATTLES_UNAVAILABLE", 
    "ROSTER_CLANMEMBERSNOTENOUGH", 
    "SORTIE_INTROVIEW_FORTBATTLES_AVAILABLE", 
    "SORTIE_INTROVIEW_FORTBATTLES_ENDOFBATTLESOON", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLE", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLESOON", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLETODAY", 
    "SORTIE_INTROVIEW_FORTBATTLES_NEXTTIMEOFBATTLETOMORROW", 
    "SORTIE_INTROVIEW_FORTBATTLES_UNAVAILABLE", 
    "SORTIE_INTROVIEW_TITLE", 
    "SORTIE_LISTVIEW_ENTERBTN", 
    "SORTIE_LISTVIEW_ENTERTEXT", 
    "SORTIE_LISTVIEW_NOTSELECTED", 
    "SORTIE_LISTVIEW_TEAMMEMBERS", 
    "SORTIE_LISTVIEW_TEAMVEHICLESSTUB", 
    "SORTIE_MEMBER_SLOT_FOR_LEGIONARY", 
    "SORTIE_MEMBER_SLOT_FOR_LEGIONARY_SEARCH", 
    "SORTIE_ROOM_CANDIDATES", 
    "SORTIE_ROOM_CHAT", 
    "SORTIE_ROOM_DESCRIPTION", 
    "SORTIE_ROOM_FIGHT", 
    "SORTIE_ROOM_INVITEFRIENDS", 
    "SORTIE_ROOM_LEAVEBTN", 
    "SORTIE_ROOM_LEVEL", 
    "SORTIE_ROOM_MEMBERS", 
    "SORTIE_ROOM_NOTREADY", 
    "SORTIE_ROOM_READY", 
    "SORTIE_ROOM_TITLE", 
    "SORTIE_SLOT_EMPTYSLOT", 
    "SORTIE_SLOT_TAKEPLACE", 
    "SORTIE_VEHICLESELECTOR_DESCRIPTION", 
    "STRONGHOLDBUILDS_DIRECTION", 
    "STRONGHOLDBUILDS_DIRECTIONENEMY", 
    "STRONGHOLDBUILDS_DIRECTION_A", 
    "STRONGHOLDBUILDS_DIRECTION_B", 
    "STRONGHOLDBUILDS_DIRECTION_C", 
    "STRONGHOLDBUILDS_DIRECTION_D", 
    "STRONGHOLDBUILDS_MAPNAME", 
    "STRONGHOLDBUILDS_MAPUNKNOWN", 
    "STRONGHOLDBUILDS_POINT1", 
    "STRONGHOLDBUILDS_POINT2", 
    "STRONGHOLDBUILDS_POINT3", 
    "STRONGHOLDBUILDS_POINT4", 
    "STRONGHOLDBUILDS_POINT5", 
    "STRONGHOLDBUILDS_POINT6", 
    "STRONGHOLDBUILDS_REWARDFIRSTTIME", 
    "STRONGHOLDBUILDS_REWARDPOINT1", 
    "STRONGHOLDBUILDS_REWARDPOINT2", 
    "STRONGHOLDBUILDS_REWARDPOINT3", 
    "STRONGHOLDBUILDS_REWARDPOINT4", 
    "STRONGHOLDBUILDS_REWARDPOINT5", 
    "STRONGHOLDBUILDS_REWARDPOINT6", 
    "STRONGHOLDBUILDS_REWARDREQUISITION", 
    "STRONGHOLDBUILDS_TOTALDESCRIPTION", 
    "STRONGHOLDBUTTONS_MAKEINVISIBLE", 
    "STRONGHOLDBUTTONS_MAKEINVISIBLESTATUS", 
    "STRONGHOLDBUTTONS_MAKEVISIBLE", 
    "STRONGHOLDBUTTONS_MAKEVISIBLESTATUS", 
    "STRONGHOLDDIRECTION_A", 
    "STRONGHOLDDIRECTION_B", 
    "STRONGHOLDDIRECTION_C", 
    "STRONGHOLDDIRECTION_D", 
    "STRONGHOLDDIRECTION_ENUM", 
    "STRONGHOLDINFO_SORTIE", 
    "STRONGHOLDINFO_STRONGHOLD", 
    "STRONGHOLDMAP_RANDOMMAP", 
    "STRONGHOLDPOPOVER_COMMANDERHEADER", 
    "STRONGHOLDPOPOVER_HEADER", 
    "STRONGHOLDRESERVE_BOOST", 
    "STRONGHOLDRESERVE_HEAVYTRUCKS", 
    "STRONGHOLDRESERVE_REQUISITION", 
    "STRONGHOLDRESERVE_SUPPORT", 
    "STRONGHOLDRESERVE_TOOLTIP_CONDITION", 
    "STRONGHOLDRESERVE_TOOLTIP_CONDITIONREQUISITION", 
    "STRONGHOLDRESERVE_TOOLTIP_HEAVYTRUCKSACTIVATION", 
    "STRONGHOLDRESERVE_TOOLTIP_REQUISITIONACTIVATION", 
    "STRONGHOLDRESERVE_TOOLTIP_SUPPORTACTIVATION", 
    "STRONGHOLDSLOT_SELECTEDVEHICLESCOUNT", 
    "STRONGHOLDTABLE_RATING", 
    "STRONGHOLDTABLE_ROSTER", 
    "STRONGHOLDTABLE_TECH", 
    "STRONGHOLDTITLE_SORTIE", 
    "STRONGHOLDTITLE_STRONGHOLD", 
    "STRONGHOLDTOOLTIPS_CROSSSWORDS", 
    "STRONGHOLDTOOLTIPS_FORTTITLE", 
    "STRONGHOLDTOOLTIPS_HOURS", 
    "STRONGHOLDTOOLTIPS_MINUTS", 
    "STRONGHOLDTOOLTIPS_SORTIETITLE", 
    "STRONGHOLD_TEAMHEADER", 
    "TOOLTIP_VEHICLETYPES_BODY", 
    "UNIT_WINDOW_WILLSEARCHPLAYERS", 
    "getDirection"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.FORTIFICATIONS.getDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, direction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.FORTIFICATIONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider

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

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider.getVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider.updateList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedID, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider.updateListItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.MessengerStorageDescriptor"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.PROTO_TYPE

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

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesDP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_makePlayerVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesDP._makePlayerVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, user, colorGetter, isPlayerSpeaking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesDP"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SortieCandidatesLegionariesDP__addAdditionalBlocks", 
    "buildList", 
    "legionariesCount"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesDP"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP._SortieCandidatesLegionariesDP__addAdditionalBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playersCount, legionariesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, candidates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP.legionariesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_StaticFormationCandidatesDP__addAdditionalBlocks", 
    "_makePlayerVO", 
    "buildList"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP._StaticFormationCandidatesDP__addAdditionalBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playersCount, legionariesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP._makePlayerVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pInfo, user, colorGetter, isPlayerSpeaking)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, candidates)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS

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

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UnitCandidatesSortKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_cmp", 
    "candidate"
  ], 
  "bases": [
    "gui.shared.sort_key.SortKey"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UnitCandidatesSortKey._cmp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UnitCandidatesSortKey"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.makeClanBattlePlayerVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.makePlayerVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.makeSortiePlayerVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.makeStaticFormationPlayerVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.makeUnitShortVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.proto_getter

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

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.rally.rally_dps.proto_getter"
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.rally.rally_dps.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesDP (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP.legionariesCount (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesLegionariesDP._SortieCandidatesLegionariesDP__addAdditionalBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.reduce (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.removeUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.removeTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.setUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.isClanMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.addUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.data_providers.BaseRallyListDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider.updateListItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider.updateList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ManualSearchDataProvider.prbEntity (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.FORTIFICATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.FORTIFICATIONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.FORTIFICATIONS.getDirection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider._makePlayerVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider._buildData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.setOnline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.hasCandidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider.rebuild (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.getRally (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.rebuildIndexes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.mapping (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.requestUpdatedItemsHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.updateList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.getItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.selectedRallyIndex (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.updateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.BaseRallyListDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIModule.BaseDAAPIModule (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.requestItemRangeHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.lengthHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.clearItemWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.requestItemAtHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.pyLength (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.setItemWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.DAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP._StaticFormationCandidatesDP__addAdditionalBlocks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.StaticFormationCandidatesDP._makePlayerVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesDP - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesDP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.SortieCandidatesDP._makePlayerVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ClanBattleCandidatesDP - **INHERITS** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CandidatesDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.ClanBattleCandidatesDP - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.ClanBattleCandidatesDP._makePlayerVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UnitCandidatesSortKey - **INHERITS** -> gui.shared.sort_key.SortKey (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.UnitCandidatesSortKey - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.UnitCandidatesSortKey._cmp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CYBERSPORT - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.CYBERSPORT - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.CYBERSPORT.window_unit_message_invalidlevelerror (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.rally.rally_dps.proto_getter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.rally.rally_dps.proto_getter.get (Runtime class dictionary)