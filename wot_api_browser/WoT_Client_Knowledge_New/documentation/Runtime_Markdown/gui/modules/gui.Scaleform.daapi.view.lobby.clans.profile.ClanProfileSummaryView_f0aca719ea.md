# gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView
- **Objects:** 223
- **Updated:** 2026-12-02 11:01:08

## Objects

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileSummaryView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "CLANS", 
    "ClanProfileSummaryView", 
    "ClanProfileSummaryViewMeta", 
    "DUMMY_UNAVAILABLE_DATA", 
    "ILobbyContext", 
    "IS_CHINA", 
    "ImagesFetchCoordinator", 
    "OpenLinkEvent", 
    "RES_ICONS", 
    "StrongholdDataReceiver", 
    "StrongholdStatisticsData", 
    "UsersInfoHelper", 
    "_DIVISIONS", 
    "_RES", 
    "_STATES", 
    "_STYLE", 
    "_stateVO", 
    "_status", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "basestring", 
    "dependency", 
    "formatField", 
    "i18n", 
    "icons", 
    "isStrongholdsEnabled", 
    "isValueAvailable", 
    "makeTooltip", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS.clanprofile_summaryview_blocklbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS.clanprofile_summaryview_statusmsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS.globalmapview_statistics10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS.globalmapview_statistics6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS.globalmapview_statistics8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_ClanProfileSummaryView__makeGeneralBlock", 
    "_ClanProfileSummaryView__makeGlobalMapBlock", 
    "_ClanProfileSummaryView__makeLeaguesBlock", 
    "_ClanProfileSummaryView__makeStatsBlock", 
    "_ClanProfileSummaryView__onServerSettingChanged", 
    "_ClanProfileSummaryView__updateStatus", 
    "_ClanProfileSummaryView__updateStrongholdBlock", 
    "_dispose", 
    "_lobbyContext", 
    "_onAppSuccessfullySent", 
    "_updateClanEmblem", 
    "_updateHeaderState", 
    "hyperLinkGotoDetailsMap", 
    "hyperLinkGotoMap", 
    "onAccountClanProfileChanged", 
    "onAccountWebVitalInfoChanged", 
    "onClanEmblem128x128Received", 
    "onClanEmblem256x256Received", 
    "onClanWebVitalInfoChanged", 
    "onUserNamesReceived", 
    "sendRequestHandler", 
    "setClanDossier"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta", 
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__makeGeneralBlock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__makeGlobalMapBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, globalMapStats, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__makeLeaguesBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leagues)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__makeStatsBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listValues)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__onServerSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__updateStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__updateStrongholdBlock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._onAppSuccessfullySent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._updateClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._updateHeaderState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.hyperLinkGotoDetailsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.hyperLinkGotoMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.onAccountClanProfileChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.onAccountWebVitalInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.onClanEmblem128x128Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.onClanEmblem256x256Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.onClanWebVitalInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, fieldName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.sendRequestHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.setClanDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "as_updateFortBlockS", 
    "as_updateGeneralBlockS", 
    "as_updateGlobalMapBlockS", 
    "as_updateLeaguesBlockS", 
    "as_updateStatusS", 
    "hyperLinkGotoDetailsMap", 
    "hyperLinkGotoMap", 
    "sendRequestHandler"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView.ClanProfileBaseView"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.as_updateFortBlockS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.as_updateGeneralBlockS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.as_updateGlobalMapBlockS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.as_updateLeaguesBlockS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.as_updateStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.hyperLinkGotoDetailsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.hyperLinkGotoMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.sendRequestHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.DUMMY_UNAVAILABLE_DATA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

--

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clearAllMappedImages", 
    "clearMappedImageByUrl", 
    "fetchImageByUrl", 
    "fini"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator.clearAllMappedImages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator.clearMappedImageByUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator.fetchImageByUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.OpenLinkEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "CLAN_CREATE", 
    "CLAN_RULES", 
    "CLAN_SEARCH", 
    "FIRE_EXTINGUISHERHELP_HELP", 
    "FORT_DESC", 
    "FRONTLINE_CHANGES", 
    "GLOBAL_MAP_CAP", 
    "GLOBAL_MAP_PROMO", 
    "GLOBAL_MAP_PROMO_SUMMARY", 
    "GLOBAL_MAP_SUMMARY", 
    "INVIETES_MANAGEMENT", 
    "LOOT_BOXES_LIST", 
    "MEDKIT_HELP", 
    "MIGRATION", 
    "OPEN_BUNDLE_STEPS", 
    "PARSED", 
    "PAYMENT", 
    "PREM_SHOP", 
    "RECOVERY_PASSWORD", 
    "REGISTRATION", 
    "REPAIRKITHELP_HELP", 
    "REPORT_CONTENT", 
    "SECURITY_SETTINGS", 
    "SPECIFIED", 
    "STEAM_SUBSCRIPTION_MANAGEMENT", 
    "SUPPORT", 
    "TOKEN_SHOP", 
    "WOT_PLUS_SHOP", 
    "WOT_PLUS_STEAM_SHOP"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_StrongholdDataReceiver__updateStrongholdStatistics", 
    "dispose", 
    "getLeaguesVO", 
    "getStatsVO", 
    "updateStrongholdStatistics"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver._StrongholdDataReceiver__updateStrongholdStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver.getLeaguesVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver.getStatsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver.updateStrongholdStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "getElo10", 
    "getElo6", 
    "getElo8", 
    "getFortBattlesIn28Days", 
    "getLeagues", 
    "getSortiesIn28Days", 
    "getStrongholdLevel", 
    "hasFortBattles", 
    "hasSorties"
  ], 
  "bases": [
    "gui.clans.items.ClanStrongholdData", 
    "gui.clans.data_wrapper.utils.FieldsCheckerMixin"
  ]
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getElo10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getElo6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getElo8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getFortBattlesIn28Days

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getLeagues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getSortiesIn28Days

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getStrongholdLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.hasFortBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.hasSorties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData"
}

**Additional Topics:** Statistics and Analytics, Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_rqCtrl", 
    "buildGuiUserData", 
    "clear", 
    "fini", 
    "getContact", 
    "getGuiUserData", 
    "getGuiUserDataWithStatus", 
    "getGuiUserName", 
    "getGuiUserRating", 
    "getUserClanAbbrev", 
    "getUserName", 
    "getUserRating", 
    "getUserRegionCode", 
    "getUserTags", 
    "lobbyContext", 
    "onUserClanAbbrevsReceived", 
    "onUserNamesReceived", 
    "onUserRatingsReceived", 
    "proto", 
    "syncUsersInfo", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView._RES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ALREADY_IN_CLAN", 
    "CANT_HANDLE_INVITES", 
    "CANT_SEE_TREASURY", 
    "CANT_SEND_INVITES", 
    "CLAN_APPLICATION_ALREADY_SENT", 
    "CLAN_CONSCRIPTION_CLOSED", 
    "CLAN_ENTER_COOLDOWN", 
    "CLAN_INVITE_ALREADY_RECEIVED", 
    "CLAN_IS_FULL", 
    "CLAN_SEND_INVITES_LIMIT_REACHED", 
    "DEFAULT", 
    "FORBIDDEN_ACCOUNT_TYPE", 
    "NO_RESTRICTIONS", 
    "OWN_CLAN", 
    "RESYNCHRONIZE", 
    "SEARCH_PATTERN_INVALID", 
    "SENT_INVITES_LIMIT_REACHED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView._STYLE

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView._stateVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView._status

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.formatField

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.isStrongholdsEnabled

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.isValueAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (getter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver._StrongholdDataReceiver__updateStrongholdStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver.updateStrongholdStatistics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver.getStatsVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver.getLeaguesVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdDataReceiver.dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.OpenLinkEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView.ClanProfileBaseView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.hyperLinkGotoDetailsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.as_updateGlobalMapBlockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.as_updateFortBlockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.as_updateLeaguesBlockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.hyperLinkGotoMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.as_updateStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.as_updateGeneralBlockS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryViewMeta.sendRequestHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator.fetchImageByUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator.clearMappedImageByUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ImagesFetchCoordinator.clearAllMappedImages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView._STYLE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView._RES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **INHERITS** -> gui.Scaleform.daapi.view.meta.ClanProfileSummaryViewMeta.ClanProfileSummaryViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **INHERITS** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.hyperLinkGotoDetailsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__makeLeaguesBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__onServerSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._updateClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.onAccountClanProfileChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.hyperLinkGotoMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.onUserNamesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__updateStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.sendRequestHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__updateStrongholdBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._updateHeaderState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.setClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.onClanWebVitalInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.onClanEmblem256x256Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._onAppSuccessfullySent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView.onAccountWebVitalInfoChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__makeStatsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__makeGlobalMapBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.ClanProfileSummaryView._ClanProfileSummaryView__makeGeneralBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData - **INHERITS** -> gui.clans.items.ClanStrongholdData (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData - **INHERITS** -> gui.clans.data_wrapper.utils.FieldsCheckerMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getLeagues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getElo8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getElo6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getStrongholdLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getElo10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.hasFortBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getSortiesIn28Days (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.getFortBattlesIn28Days (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileSummaryView.StrongholdStatisticsData.hasSorties (Runtime class dictionary)