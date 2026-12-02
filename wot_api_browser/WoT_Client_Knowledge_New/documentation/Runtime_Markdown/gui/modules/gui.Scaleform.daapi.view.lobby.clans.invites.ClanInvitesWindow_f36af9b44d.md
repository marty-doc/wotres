# gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow
- **Objects:** 250
- **Updated:** 2026-12-02 11:01:05

## Objects

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "CLANS", 
    "CLANS_ALIASES", 
    "CLAN_INVITE_STATES", 
    "ClanApplicationsCtx", 
    "ClanEmblemsHelper", 
    "ClanInvitesCtx", 
    "ClanInvitesPaginator", 
    "ClanInvitesWindow", 
    "ClanInvitesWindowMeta", 
    "ClanListener", 
    "CoolDownEvent", 
    "CooldownHelper", 
    "IWebController", 
    "LOG_DEBUG", 
    "R", 
    "RES_ICONS", 
    "WebRequestDataType", 
    "_PaginatorsController", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "formatField", 
    "formatters", 
    "gui", 
    "i18n", 
    "makeTooltip", 
    "partial", 
    "showClanSendInviteWindow", 
    "text_styles", 
    "viewitems", 
    "viewvalues", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 514, 
  "attribute_names": [
    "CLANINVITESWINDOW_DATAUPDATED", 
    "CLANINVITESWINDOW_DUMMY_NOACTUALREQUESTS_LINK", 
    "CLANINVITESWINDOW_DUMMY_NOACTUALREQUESTS_TEXT", 
    "CLANINVITESWINDOW_DUMMY_NOACTUALREQUESTS_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOEXPIREDREQUESTS_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITESACTUAL_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITESEXPIRED_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITESPROCESSED_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITES_INVITE", 
    "CLANINVITESWINDOW_DUMMY_NOINVITES_TEXT", 
    "CLANINVITESWINDOW_DUMMY_NOINVITES_TITLE", 
    "CLANINVITESWINDOW_DUMMY_NOPROCESSEDREQUESTS_TITLE", 
    "CLANINVITESWINDOW_DUMMY_SERVERERROR_TEXT", 
    "CLANINVITESWINDOW_DUMMY_SERVERERROR_TITLE", 
    "CLANINVITESWINDOW_FILTERS_ACTUAL", 
    "CLANINVITESWINDOW_FILTERS_ALL", 
    "CLANINVITESWINDOW_FILTERS_EXPIRED", 
    "CLANINVITESWINDOW_FILTERS_HASANSWER", 
    "CLANINVITESWINDOW_FILTERS_PROCESSED", 
    "CLANINVITESWINDOW_HEADER_FREEPLACESINCLAN", 
    "CLANINVITESWINDOW_HEADER_INVITEINCLAN", 
    "CLANINVITESWINDOW_HEADER_TOOLTIPS_INFO", 
    "CLANINVITESWINDOW_HEADER_TOOLTIPS_NOPLACES", 
    "CLANINVITESWINDOW_HEADER_TOOLTIPS_RECRUITEMENTSTOPPED", 
    "CLANINVITESWINDOW_STATUS_ACCEPTED", 
    "CLANINVITESWINDOW_STATUS_DAYSLEFT", 
    "CLANINVITESWINDOW_STATUS_DECLINED", 
    "CLANINVITESWINDOW_STATUS_ERROR", 
    "CLANINVITESWINDOW_STATUS_EXPIRED", 
    "CLANINVITESWINDOW_STATUS_HOURSLEFT", 
    "CLANINVITESWINDOW_STATUS_MINUTESLEFT", 
    "CLANINVITESWINDOW_STATUS_SENT", 
    "CLANINVITESWINDOW_TABINVITES", 
    "CLANINVITESWINDOW_TABLE_ACTIONS", 
    "CLANINVITESWINDOW_TABLE_INVITEBUTTON", 
    "CLANINVITESWINDOW_TABLE_SENT", 
    "CLANINVITESWINDOW_TABLE_SHOWMORE", 
    "CLANINVITESWINDOW_TABLE_STATUS", 
    "CLANINVITESWINDOW_TABLE_USERNAME", 
    "CLANINVITESWINDOW_TABREQUESTS", 
    "CLANINVITESWINDOW_TITLE", 
    "CLANINVITESWINDOW_TOOLTIPS_HEADER_INVITEBUTTON", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_BYUSER", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_INVITEACCEPTED", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_INVITEDECLINED", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_INVITESENT", 
    "CLANINVITESWINDOW_TOOLTIPS_INVITE_SENDER", 
    "CLANINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_DISABLED", 
    "CLANINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_ENABLED", 
    "CLANINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_ENABLEDTRYTOREFRESH", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_BYUSER", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTACCEPTED", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTDECLINED", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTEXPIRED", 
    "CLANINVITESWINDOW_TOOLTIPS_REQUEST_REQUESTSENT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_CANTACCEPTREQUESTDUETOCD_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_CANTACCEPTREQUEST_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_CANTSENDINVITE_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_INVITEBUTTON", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_PERSONALRATING", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_PERSONALRATING_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_PERSONALRATING_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_SENT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_SENT_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_SENT_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_USERNAME", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_USERNAME_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_USERNAME_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_AWGEXP", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_AWGEXP_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_AWGEXP_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_BATTLESCOUNT", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_BATTLESCOUNT_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_BATTLESCOUNT_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_MESSAGE", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_MESSAGE_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_MESSAGE_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_PERSONALRATING", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_PERSONALRATING_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_PERSONALRATING_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_STATUS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_STATUS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_STATUS_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_USERNAME", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_USERNAME_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_USERNAME_HEADER", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_WINS", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_WINS_BODY", 
    "CLANINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_WINS_HEADER", 
    "CLANINVITE_NOTIFICATION_USERNAMEERROR", 
    "CLANLANDING_NOTIFICATION_ARCHIVED", 
    "CLANLANDING_NOTIFICATION_COMMONERROR", 
    "CLANLANDING_NOTIFICATION_DELETED", 
    "CLANLANDING_NOTIFICATION_EDITED", 
    "CLANLANDING_NOTIFICATION_LENGTHEXCEEDED", 
    "CLANLANDING_NOTIFICATION_LIMITREACHED", 
    "CLANLANDING_NOTIFICATION_NOPERMISSION", 
    "CLANLANDING_NOTIFICATION_NOTEXIST", 
    "CLANLANDING_NOTIFICATION_RULESVIOLATED", 
    "CLANPERSONALINVITESWINDOW_ACTUALINVITES", 
    "CLANPERSONALINVITESWINDOW_DECLINESELECTED", 
    "CLANPERSONALINVITESWINDOW_HEADERTEXT", 
    "CLANPERSONALINVITESWINDOW_LOADING", 
    "CLANPERSONALINVITESWINDOW_NOINVITES", 
    "CLANPERSONALINVITESWINDOW_SELECTALL", 
    "CLANPERSONALINVITESWINDOW_TABLE_ACTIONS", 
    "CLANPERSONALINVITESWINDOW_TABLE_CLANNAME", 
    "CLANPERSONALINVITESWINDOW_TABLE_STATUS", 
    "CLANPERSONALINVITESWINDOW_TITLE", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_DISABLED", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_REFRESHBUTTON_ENABLED", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_CANTACCEPTREQUESTDUETOCD_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_AWGEXP_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_BATTLESCOUNT_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_CLANNAME", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_CLANNAME_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_CLANNAME_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_MESSAGE_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_RATING", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_RATING_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_RATING_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_STATUS_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_INVITES_WINS_HEADER", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS_BODY", 
    "CLANPERSONALINVITESWINDOW_TOOLTIPS_TABLE_REQUESTS_ACTIONS_HEADER", 
    "CLANPROFILE_CLANJOINAWARD_BTNACTION", 
    "CLANPROFILE_CLANJOINAWARD_BTNCLOSE", 
    "CLANPROFILE_CLANJOINAWARD_HEADER", 
    "CLANPROFILE_CLANJOINAWARD_SECONDARYTEXT", 
    "CLANPROFILE_CLANJOINAWARD_TITLE", 
    "CLANPROFILE_CLANJOINAWARD_YOURCLAN", 
    "CLANPROFILE_FORTIFICATIONINFO_DUMMY_BODY", 
    "CLANPROFILE_FORTIFICATIONINFO_DUMMY_HEADER", 
    "CLANPROFILE_MAINWINDOWTAB_FORTIFICATION", 
    "CLANPROFILE_MAINWINDOWTAB_GLOBALMAP", 
    "CLANPROFILE_MAINWINDOWTAB_PERSONNEL", 
    "CLANPROFILE_MAINWINDOWTAB_STRONGHOLDS", 
    "CLANPROFILE_MAINWINDOWTAB_SUMMARY", 
    "CLANPROFILE_MAINWINDOW_DUMMY_BODY", 
    "CLANPROFILE_MAINWINDOW_DUMMY_HEADER", 
    "CLANPROFILE_MAINWINDOW_TITLE", 
    "CLANPROFILE_SENDINVITESWINDOW_TITLE", 
    "CLANPROFILE_SENDINVITESWINDOW_TOOLTIP_MASSSENDBLOCKED", 
    "CLANPROFILE_SENDINVITESWINDOW_TOOLTIP_MASSSENDBLOCKED_ATTENTION", 
    "CLANPROFILE_SENDINVITESWINDOW_TOOLTIP_MASSSENDBLOCKED_BODY", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_BATTLESCOUNT", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_BATTLESPERDAY", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_COMMANDER", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_EMPTYFORT", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_EMPTYGLOBALMAP", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_ENUM", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_FORTLEVEL", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_GOLD", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_HASNOBATTLES", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_PROVINCES", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_RAGELEVEL10", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_RAGELEVEL6", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_RAGELEVEL8", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_SORTIESPERDAY", 
    "CLANPROFILE_SUMMARYVIEW_BLOCKLBL_TOTALPLAYERS", 
    "CLANPROFILE_SUMMARYVIEW_BUTTONLBL_DETAILS", 
    "CLANPROFILE_SUMMARYVIEW_BUTTONLBL_NAVIGATION", 
    "CLANPROFILE_SUMMARYVIEW_BUTTONLBL_REQUEST", 
    "CLANPROFILE_SUMMARYVIEW_DEFAULTCLANDESCR", 
    "CLANPROFILE_SUMMARYVIEW_LINKS_DETAILSMAP", 
    "CLANPROFILE_SUMMARYVIEW_LINKS_GOTOMAP", 
    "CLANPROFILE_SUMMARYVIEW_NODATA", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_BANNED", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_DETAILSCONDITIONS", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_ENUM", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_INANOTHERCLAN", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_INVITATIONSUBMITTED", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_INVITELIMIT", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_REQUESTLIMIT", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_REQUESTNOTBECONSIDERED", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_REQUESTSUBMITTED", 
    "CLANPROFILE_SUMMARYVIEW_STATUSMSG_RESYNCHRONIZE", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_BATTLES_COUNT_28_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_BATTLES_COUNT_28_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_ELO_RAGE_10_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_ELO_RAGE_10_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_ELO_RAGE_6_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_ELO_RAGE_6_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_ELO_RAGE_8_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_ELO_RAGE_8_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_LEVEL_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_LEVEL_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_SORTIE_COUNT_28_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_FORT_SORTIE_COUNT_28_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_BATTLES_COUNT_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_BATTLES_COUNT_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_ELO_RAGE_10_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_ELO_RAGE_10_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_ELO_RAGE_6_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_ELO_RAGE_6_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_ELO_RAGE_8_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_ELO_RAGE_8_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_PROVINCE_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_GMAP_PROVINCE_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_INVITESHASBEENREACHED", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_INVITESHASBEENREACHED_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_INVITESHASBEENREACHED_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_LIMITHASBEENREACHED_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_LIMITHASBEENREACHED_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_RECEIVINGREQUESTSCLOSED", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_RECEIVINGREQUESTSCLOSED_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_JOINUNAVAILABLE_RECEIVINGREQUESTSCLOSED_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_RATINGOUTDATED_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_RATINGOUTDATED_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_TOTALRATING", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_TOTALRATING_BODY", 
    "CLANPROFILE_SUMMARYVIEW_TOOLTIP_TOTALRATING_HEADER", 
    "CLANPROFILE_SUMMARYVIEW_TOTALRAGE", 
    "CLAN_HEADER_CHATCHANNELBTN", 
    "CLAN_HEADER_CHATCHANNELBTN_TOOLTIP", 
    "CLAN_HEADER_CHATCHANNELBTN_TOOLTIP_BODY", 
    "CLAN_HEADER_CHATCHANNELBTN_TOOLTIP_HEADER", 
    "CLAN_HEADER_CREATIONDATE", 
    "CLAN_HEADER_INVITESANDREQUESTS", 
    "CLAN_HEADER_REQUESTSENT", 
    "CLAN_HEADER_SENDREQUESTBTN", 
    "CLAN_HEADER_SENDREQUESTBTN_TOOLTIP", 
    "CLAN_HEADER_SENDREQUESTBTN_TOOLTIP_BODY", 
    "CLAN_HEADER_SENDREQUESTBTN_TOOLTIP_HEADER", 
    "CLAN_POST_COMBATOFFICER", 
    "CLAN_POST_COMMANDER", 
    "CLAN_POST_EXECUTIVEOFFICER", 
    "CLAN_POST_INTELLIGENCEOFFICER", 
    "CLAN_POST_JUNIOROFFICER", 
    "CLAN_POST_PERSONNELOFFICER", 
    "CLAN_POST_PRIVATE", 
    "CLAN_POST_QUARTERMASTER", 
    "CLAN_POST_RECRUIT", 
    "CLAN_POST_RECRUITER", 
    "CLAN_POST_RESERVIST", 
    "FORT_HEADER_CLANPROFILEBTNLBL", 
    "GLOBALMAPVIEW_LEVEL10", 
    "GLOBALMAPVIEW_LEVEL6", 
    "GLOBALMAPVIEW_LEVEL8", 
    "GLOBALMAPVIEW_NOINCOME_TOOLTIP", 
    "GLOBALMAPVIEW_NOINCOME_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_NOINCOME_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_NOPROVINCE", 
    "GLOBALMAPVIEW_POPULARPRIMETIME", 
    "GLOBALMAPVIEW_PROMO_DESCRIPTION", 
    "GLOBALMAPVIEW_PROMO_HEADER", 
    "GLOBALMAPVIEW_PROMO_INFOLINK", 
    "GLOBALMAPVIEW_PROMO_MAPLINK", 
    "GLOBALMAPVIEW_STATISTICS10_BATTLES", 
    "GLOBALMAPVIEW_STATISTICS10_BATTLES_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS10_BATTLES_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS10_ELORATING", 
    "GLOBALMAPVIEW_STATISTICS10_ELORATING_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS10_ELORATING_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS10_ENUM", 
    "GLOBALMAPVIEW_STATISTICS10_FAVORITEMAP", 
    "GLOBALMAPVIEW_STATISTICS10_FAVORITEMAP_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS10_FAVORITEMAP_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS10_PLACE", 
    "GLOBALMAPVIEW_STATISTICS10_PLACE_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS10_PLACE_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS10_WINS", 
    "GLOBALMAPVIEW_STATISTICS10_WINS_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS10_WINS_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS6_BATTLES", 
    "GLOBALMAPVIEW_STATISTICS6_BATTLES_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS6_BATTLES_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS6_ELORATING", 
    "GLOBALMAPVIEW_STATISTICS6_ELORATING_TOOLTIP_BODY", 
    "GLOBALMAPVIEW_STATISTICS6_ELORATING_TOOLTIP_HEADER", 
    "GLOBALMAPVIEW_STATISTICS6_ENUM"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.clanprofile_summaryview_blocklbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.clanprofile_summaryview_statusmsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.globalmapview_statistics10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.globalmapview_statistics6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.globalmapview_statistics8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "CLAN_PERSONAL_INVITES_VIEW_ALIAS", 
    "CLAN_PERSONAL_INVITES_WINDOW_PY", 
    "CLAN_PERSONAL_INVITES_WINDOW_UI", 
    "CLAN_PROFILE_GLOBALMAP_INFO_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_INFO_VIEW_LINKAGE", 
    "CLAN_PROFILE_GLOBALMAP_PROMO_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_PROMO_VIEW_LINKAGE", 
    "CLAN_PROFILE_GLOBALMAP_VIEW_ALIAS", 
    "CLAN_PROFILE_GLOBALMAP_VIEW_LINKAGE", 
    "CLAN_PROFILE_INVITES_VIEW_ALIAS", 
    "CLAN_PROFILE_INVITES_VIEW_LINKAGE", 
    "CLAN_PROFILE_INVITES_WINDOW_PY", 
    "CLAN_PROFILE_MAIN_WINDOW_PY", 
    "CLAN_PROFILE_MAIN_WINDOW_UI", 
    "CLAN_PROFILE_PERSONNEL_VIEW_ALIAS", 
    "CLAN_PROFILE_PERSONNEL_VIEW_LINKAGE", 
    "CLAN_PROFILE_PROVINCE_RENDERER", 
    "CLAN_PROFILE_REQUESTS_VIEW_ALIAS", 
    "CLAN_PROFILE_REQUESTS_VIEW_LINKAGE", 
    "CLAN_PROFILE_SELF_PROVINCE_RENDERER", 
    "CLAN_PROFILE_SEND_INVITES_WINDOW_PY", 
    "CLAN_PROFILE_STRONGHOLDS_VIEW_ALIAS", 
    "CLAN_PROFILE_STRONGHOLDS_VIEW_LINKAGE", 
    "CLAN_PROFILE_SUMMARY_VIEW_ALIAS", 
    "CLAN_PROFILE_SUMMARY_VIEW_LINKAGE", 
    "CLAN_PROFILE_TABLE_STATISTICS_VIEW_ALIAS", 
    "CLAN_PROFILE_TABLE_STATISTICS_VIEW_LINKAGE", 
    "CLAN_SEARCH_INFO_PY", 
    "CLAN_SEARCH_WINDOW_PY", 
    "INVITE_WINDOW_DUMMY_NO_ACTUAL", 
    "INVITE_WINDOW_DUMMY_NO_EXPIRED", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_ACTUAL", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_ALL", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_EXPIRED", 
    "INVITE_WINDOW_DUMMY_NO_INVITES_PROCESSED", 
    "INVITE_WINDOW_DUMMY_NO_PERSONAL_INVITES", 
    "INVITE_WINDOW_DUMMY_NO_PROCESSED", 
    "INVITE_WINDOW_DUMMY_SERVER_ERROR", 
    "INVITE_WINDOW_FILTER_ACTUAL", 
    "INVITE_WINDOW_FILTER_ALL", 
    "INVITE_WINDOW_FILTER_EXPIRED", 
    "INVITE_WINDOW_FILTER_PROCESSED", 
    "INVITE_WINDOW_INVITES_FILTERS", 
    "INVITE_WINDOW_REQUESTS_FILTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLAN_INVITE_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ACCEPTED", 
    "ACTIVE", 
    "ALL", 
    "DECLINED", 
    "DECLINED_RESENT", 
    "DELETED", 
    "ERROR", 
    "EXPIRED", 
    "EXPIRED_RESENT", 
    "PROCESSED", 
    "isActive"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLAN_INVITE_STATES.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLAN_INVITE_STATES"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getClanDbID", 
    "getDataObj", 
    "getRequestType", 
    "getStatuses", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ClanEmblemsHelper__default", 
    "_ClanEmblemsHelper__makeRequest", 
    "getDefaultClanEmblem", 
    "onClanEmblem128x128Received", 
    "onClanEmblem16x16Received", 
    "onClanEmblem256x256Received", 
    "onClanEmblem32x32Received", 
    "onClanEmblem64x64Received", 
    "requestClanEmblem128x128", 
    "requestClanEmblem16x16", 
    "requestClanEmblem256x256", 
    "requestClanEmblem32x32", 
    "requestClanEmblem64x64"
  ], 
  "bases": [
    "gui.shared.image_helper.ImageHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, size, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.getDefaultClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem128x128Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem16x16Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem256x256Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem32x32Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem64x64Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem128x128

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem256x256

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem32x32

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem64x64

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getClanDbID", 
    "getDataObj", 
    "getRequestType", 
    "getStatuses", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.PaginatorCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ClanInvitesPaginator__checkUserName", 
    "_ClanInvitesPaginator__getSlice", 
    "_ClanInvitesPaginator__rebuildMapping", 
    "_ClanInvitesPaginator__requestInvites", 
    "_ClanInvitesPaginator__sendRequest", 
    "_ClanInvitesPaginator__updateInvite", 
    "_request", 
    "accept", 
    "canMoveLeft", 
    "canMoveRight", 
    "decline", 
    "getInviteByDbID", 
    "getLastResult", 
    "getLastSort", 
    "getLastStatus", 
    "getStatuses", 
    "getTotalCount", 
    "getUserName", 
    "isInProgress", 
    "isSynced", 
    "markAsUnSynced", 
    "onUserNamesReceived", 
    "refresh", 
    "resend", 
    "setStatuses", 
    "sort"
  ], 
  "bases": [
    "gui.shared.utils.ListPaginator.ListPaginator", 
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__checkUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__getSlice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offset, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__rebuildMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__requestInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__updateInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteWrapper, statusData, sender, senderName, changerName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.accept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteDbId, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.canMoveLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.canMoveRight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.decline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteDbId, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getInviteByDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getLastResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getLastSort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getLastStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.isInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.markAsUnSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.resend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteDbId, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.setStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.sort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sort)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_ClanInvitesWindow__coolDownRequests", 
    "_ClanInvitesWindow__updateTabsState", 
    "_dispose", 
    "_onCooldownHandle", 
    "_onPaginatorListChanged", 
    "_onRegisterFlashComponent", 
    "_populate", 
    "_updateClanEmblem", 
    "_updateClanInfo", 
    "_updateHeaderState", 
    "clanInfo", 
    "clanProfile", 
    "formatInvitesCount", 
    "onAccountClanProfileChanged", 
    "onClanEmblem128x128Received", 
    "onClanEnableChanged", 
    "onClanInfoReceived", 
    "onInvitesButtonClick", 
    "onWindowClose", 
    "paginatorsController", 
    "resyncClanInfo", 
    "showWaiting"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanInvitesWindowMeta.ClanInvitesWindowMeta", 
    "gui.clans.clan_helpers.ClanListener", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._ClanInvitesWindow__updateTabsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._onCooldownHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInCooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._onPaginatorListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, f, selectedID, isFullUpdate, isReqInCoolDown, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._onRegisterFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewPy, alias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._updateClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._updateClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._updateHeaderState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.clanInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.clanProfile

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.formatInvitesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paginator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onAccountClanProfileChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, profile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onClanEmblem128x128Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onClanEnableChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onClanInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onInvitesButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.paginatorsController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.resyncClanInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.showWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setClanEmblemS", 
    "as_setClanInfoS", 
    "as_setControlsEnabledS", 
    "as_setDataS", 
    "as_setHeaderStateS", 
    "onInvitesButtonClick"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setClanEmblemS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setClanInfoS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setControlsEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setHeaderStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.onInvitesButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "settingsCore", 
    "startClanListening", 
    "stopClanListening", 
    "webCtrl"
  ], 
  "bases": [
    "gui.clans.interfaces.IClanListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener.startClanListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener.stopClanListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CoolDownEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BATTLE", 
    "BATTLE_ACTION", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PREBATTLE", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._checkCooldowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._handleSetCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._loadCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._onCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.R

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.WebRequestDataType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 123, 
  "attribute_names": [
    "ACCEPT_APPLICATION", 
    "ACCEPT_INVITE", 
    "ACCOUNT_APPLICATIONS_COUNT", 
    "ACCOUNT_INVITES", 
    "AGATE_GET_INVENTORY_ENTITLEMENTS_V5", 
    "AGATE_INVENTORY_ENTITLEMENTS", 
    "CLANS_INFO", 
    "CLAN_ACCOUNTS", 
    "CLAN_APPLICATIONS", 
    "CLAN_FAVOURITE_ATTRS", 
    "CLAN_GLOBAL_MAP_STATS", 
    "CLAN_GM_FRONTS", 
    "CLAN_INFO", 
    "CLAN_INVITATIONS_COUNT", 
    "CLAN_INVITES", 
    "CLAN_MEMBERS", 
    "CLAN_MEMBERS_RATING", 
    "CLAN_PROVINCES", 
    "CLAN_RATINGS", 
    "CLAN_SUPPLY_CLAIM_QUESTS_REWARDS", 
    "CLAN_SUPPLY_GET_PROGRESSION_PROGRESS", 
    "CLAN_SUPPLY_GET_PROGRESSION_SETTINGS", 
    "CLAN_SUPPLY_GET_QUESTS", 
    "CLAN_SUPPLY_GET_SETTINGS", 
    "CLAN_SUPPLY_POST_QUESTS", 
    "CLAN_SUPPLY_PURCHASE_PROGRESSION_STAGE", 
    "CRAFTMACHINE_MODULES_INFO", 
    "CREATE_APPLICATIONS", 
    "CREATE_INVITES", 
    "DECLINE_APPLICATION", 
    "DECLINE_INVITE", 
    "DECLINE_INVITES", 
    "DELETE_BEST_FRIEND", 
    "EVENT_BOARDS_GET_EVENTS_DATA", 
    "EVENT_BOARDS_GET_HANGAR_FLAG", 
    "EVENT_BOARDS_GET_LEADERBOARD", 
    "EVENT_BOARDS_GET_MY_EVENT_TOP", 
    "EVENT_BOARDS_GET_MY_LEADERBOARD_POSITION", 
    "EVENT_BOARDS_GET_PLAYER_DATA", 
    "EVENT_BOARDS_GET_PLAYER_PROGRESSION", 
    "EVENT_BOARDS_JOIN_EVENT", 
    "EVENT_BOARDS_LEAVE_EVENT", 
    "FRIEND_LIST", 
    "FRIEND_STATE", 
    "GET_ACCOUNT_APPLICATIONS", 
    "GET_RECOMMENDED_CLANS", 
    "GIFT_SYSTEM_POST_GIFT", 
    "GIFT_SYSTEM_STATE", 
    "HOF_USER_EXCLUDE", 
    "HOF_USER_INFO", 
    "HOF_USER_RESTORE", 
    "INGAME_TOURNAMENT_GET_DATA", 
    "LOGIN", 
    "LOGOUT", 
    "MAPBOX_PROGRESSION", 
    "MAPBOX_SURVEY_COMPLETE", 
    "MAPBOX_SURVEY_URL", 
    "PING", 
    "PLATFORM_FETCH_PRODUCT_LIST", 
    "PLATFORM_GET_USER_SUBSCRIPTIONS", 
    "POST_GATHER_FRIEND_NY_RESOURCES", 
    "PROMO_GET_TEASER", 
    "PROMO_GET_UNREAD", 
    "PROMO_SEND_LOG", 
    "PROMO_TEASER_SHOWN", 
    "PUT_BEST_FRIEND", 
    "RANKED_LEAGUE_POSITION", 
    "RANKED_YEAR_POSITION", 
    "SEARCH_CLANS", 
    "SPA_GET_ACCOUNT_ATTRIBUTE", 
    "STRONGHOLD_ASSIGN", 
    "STRONGHOLD_BATTLE_QUEUE", 
    "STRONGHOLD_CHANGE_OPENED", 
    "STRONGHOLD_EVENT_CLAN_INFO", 
    "STRONGHOLD_EVENT_GET_FROZEN_VEHICLES", 
    "STRONGHOLD_EVENT_SETTINGS", 
    "STRONGHOLD_EVENT_UNFREEZE_VEHICLE", 
    "STRONGHOLD_GIVE_LEADERSHIP", 
    "STRONGHOLD_INFO", 
    "STRONGHOLD_JOIN_BATTLE", 
    "STRONGHOLD_KICK", 
    "STRONGHOLD_LEAVE", 
    "STRONGHOLD_LEAVE_MODE", 
    "STRONGHOLD_MATCHMAKING_INFO", 
    "STRONGHOLD_SEND_INVITE", 
    "STRONGHOLD_SET_EQUIPMENT_COMMANDER", 
    "STRONGHOLD_SET_PLAYER_STATE", 
    "STRONGHOLD_SET_RESERVE", 
    "STRONGHOLD_SET_SLOT_VEHICLES_FILTER", 
    "STRONGHOLD_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "STRONGHOLD_SET_VEHICLE", 
    "STRONGHOLD_SLOT_VEHICLE_FILTERS_UPDATE", 
    "STRONGHOLD_STATISTICS", 
    "STRONGHOLD_STOP_PLAYERS_MATCHING", 
    "STRONGHOLD_TAKE_LEADERSHIP", 
    "STRONGHOLD_UNASSIGN", 
    "STRONGHOLD_UNSET_RESERVE", 
    "STRONGHOLD_UPDATE", 
    "TOURNAMENT_ASSIGN", 
    "TOURNAMENT_BATTLE_QUEUE", 
    "TOURNAMENT_CHANGE_OPENED", 
    "TOURNAMENT_GIVE_LEADERSHIP", 
    "TOURNAMENT_JOIN_BATTLE", 
    "TOURNAMENT_KICK", 
    "TOURNAMENT_LEAVE", 
    "TOURNAMENT_LEAVE_MODE", 
    "TOURNAMENT_MATCHMAKING_INFO", 
    "TOURNAMENT_SEND_INVITE", 
    "TOURNAMENT_SET_PLAYER_STATE", 
    "TOURNAMENT_SET_SLOT_VEHICLES_FILTER", 
    "TOURNAMENT_SET_SLOT_VEHICLE_TYPE_FILTER", 
    "TOURNAMENT_SET_VEHICLE", 
    "TOURNAMENT_SLOT_VEHICLE_FILTERS_UPDATE", 
    "TOURNAMENT_STOP_PLAYERS_MATCHING", 
    "TOURNAMENT_TAKE_LEADERSHIP", 
    "TOURNAMENT_UPDATE", 
    "UI_LOGGING_SESSION", 
    "W2GT_DATA", 
    "WOTLDA_GET_LOADOUTS", 
    "WOT_SHOP_BUY_STOREFRONT_PRODUCT", 
    "WOT_SHOP_GET_STOREFRONT_PRODUCTS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_PaginatorsController__addPaginator", 
    "_PaginatorsController__setUpPaginators", 
    "clanCtrl", 
    "getPanginator", 
    "isInProgress", 
    "markPanginatorsAsUnSynced", 
    "removeCallbacks", 
    "resetAllPanginators", 
    "setCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController._PaginatorsController__addPaginator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias, f, panginator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController._PaginatorsController__setUpPaginators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.getPanginator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias, f)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.isInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.markPanginatorsAsUnSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.removeCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.resetAllPanginators

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.setCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.formatField

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.showClanSendInviteWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanDbID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.getPanginator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.markPanginatorsAsUnSynced (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController._PaginatorsController__setUpPaginators (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.setCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.resetAllPanginators (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.isInProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController._PaginatorsController__addPaginator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow._PaginatorsController.removeCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx - **INHERITS** -> gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getDataObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesCtx.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx - **INHERITS** -> gui.wgcg.base.contexts.PaginatorCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getDataObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanApplicationsCtx.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._loadCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._checkCooldowns (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._onCooldownTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper.isInCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CooldownHelper._handleSetCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **INHERITS** -> gui.shared.image_helper.ImageHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem128x128 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem256x256 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.getDefaultClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem64x64Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem256x256Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem16x16Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.onClanEmblem32x32Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem32x32 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanEmblemsHelper.requestClanEmblem64x64 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **INHERITS** -> gui.Scaleform.daapi.view.meta.ClanInvitesWindowMeta.ClanInvitesWindowMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **INHERITS** -> gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **INHERITS** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.paginatorsController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.clanProfile (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._updateClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onInvitesButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onAccountClanProfileChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.formatInvitesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._ClanInvitesWindow__updateTabsState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onClanInfoReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._updateHeaderState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.onClanEnableChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.clanInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._onCooldownHandle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow.resyncClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._onRegisterFlashComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._updateClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindow._onPaginatorListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CoolDownEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow - **IMPORTS** -> gui (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getAccountProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.requestUsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getClanCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isLoggedOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.login (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.resyncLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getWebRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.onStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLAN_INVITE_STATES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLAN_INVITE_STATES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setControlsEnabledS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setClanEmblemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setClanInfoS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.onInvitesButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesWindowMeta.as_setHeaderStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **INHERITS** -> gui.shared.utils.ListPaginator.ListPaginator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **INHERITS** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.sort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__updateInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__rebuildMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__getSlice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.accept (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.onUserNamesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getTotalCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getLastSort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.isSynced (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getInviteByDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__requestInvites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.decline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.markAsUnSynced (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.isInProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator._ClanInvitesPaginator__checkUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getLastResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getLastStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.getStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.canMoveRight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.canMoveLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.resend (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanInvitesPaginator.setStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener - **INHERITS** -> gui.clans.interfaces.IClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener.startClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.ClanListener.stopClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow.CLANS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindow - **IMPORTS** -> gui.clans.formatters (Runtime module namespace reference)