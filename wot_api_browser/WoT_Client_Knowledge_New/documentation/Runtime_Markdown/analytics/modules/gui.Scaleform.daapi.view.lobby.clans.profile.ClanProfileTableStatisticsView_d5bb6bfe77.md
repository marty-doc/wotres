# gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Statistics and Analytics
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView
- **Objects:** 87
- **Updated:** 2026-12-02 11:01:08

## Objects

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfileTableStatisticsView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "CLANS", 
    "CLANS_ALIASES", 
    "ClanProfileTableStatisticsView", 
    "ClanProfileTableStatisticsViewMeta", 
    "IWebController", 
    "LOG_ERROR", 
    "SortableDAAPIDataProvider", 
    "_ClanProfileProvinceDataProvider", 
    "_SORT_IDS", 
    "_ms", 
    "_packColumn", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "formatField", 
    "formatters", 
    "getI18ArenaById", 
    "icons", 
    "int2roman", 
    "isValueAvailable", 
    "makeTooltip", 
    "sortByFields", 
    "text_styles", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS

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

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.clanprofile_summaryview_blocklbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.clanprofile_summaryview_statusmsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.globalmapview_statistics10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.globalmapview_statistics6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.globalmapview_statistics8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS_ALIASES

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

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_dispose", 
    "_prepareHeaders", 
    "clanCtrl", 
    "setProxy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanProfileTableStatisticsViewMeta.ClanProfileTableStatisticsViewMeta"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView._prepareHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, showTreasury, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView.setProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_getDPS", 
    "as_setAdditionalTextS", 
    "as_setDataS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta.as_getDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta.as_setAdditionalTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController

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

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getSelectedIdxHandler", 
    "pyGetSelectedIdx", 
    "pyRequestItemAt", 
    "pyRequestItemRange", 
    "pySortOn", 
    "sortOnHandler", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.getSelectedIdxHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pyRequestItemAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pyRequestItemRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.sortOnHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_ClanProfileProvinceDataProvider__getDays", 
    "_ClanProfileProvinceDataProvider__getFront", 
    "_ClanProfileProvinceDataProvider__getIncome", 
    "_ClanProfileProvinceDataProvider__getMap", 
    "_ClanProfileProvinceDataProvider__getPrimeTime", 
    "_ClanProfileProvinceDataProvider__getProvinceName", 
    "_ClanProfileProvinceDataProvider__isRobbed", 
    "_ClanProfileProvinceDataProvider__sortingMethod", 
    "_makeVO", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getCommonRevenue", 
    "getSelectedIdx", 
    "getVO", 
    "pyGetSelectedIdx", 
    "pySortOn", 
    "rebuildList", 
    "refreshItem", 
    "setSelectedID", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getDays

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, province)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getFront

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, province)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getIncome

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, province)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, province)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getPrimeTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, province)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getProvinceName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, province)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__isRobbed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, province)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__sortingMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, field)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, province)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, provinces)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.getCommonRevenue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.getSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.rebuildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.refreshItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache, clanDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._SORT_IDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DAYS", 
    "FRONT", 
    "INCOME", 
    "MAP", 
    "PRIMETIME", 
    "PROVINCE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._packColumn

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.formatField

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.getI18ArenaById

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaId)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.isValueAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (getter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.sortByFields

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getAccountProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.requestUsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getClanCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isLoggedOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.login (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.resyncLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getWebRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.onStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta.as_setAdditionalTextS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta.as_getDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsViewMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView - **IMPORTS** -> gui.clans.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.getCommonRevenue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__isRobbed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__sortingMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getDays (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getIncome (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getFront (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getProvinceName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.refreshItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._ClanProfileProvinceDataProvider__getPrimeTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._ClanProfileProvinceDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView - **INHERITS** -> gui.Scaleform.daapi.view.meta.ClanProfileTableStatisticsViewMeta.ClanProfileTableStatisticsViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView.setProxy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.ClanProfileTableStatisticsView._prepareHeaders (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileTableStatisticsView._SORT_IDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)