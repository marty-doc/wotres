# gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo
- **Objects:** 83
- **Updated:** 2026-12-02 11:01:08

## Objects

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/clans/search/ClanSearchInfo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "CLANS", 
    "CLIENT_CLAN_RESTRICTIONS", 
    "ClanEmblemsHelper", 
    "ClanListener", 
    "ClanSearchInfo", 
    "ClanSearchInfoMeta", 
    "CreateApplicationCtx", 
    "HeaderItemsTypes", 
    "MAX_CLAN_MEMBERS_COUNT", 
    "ProfileUtils", 
    "SystemMessages", 
    "_ClanAdapter", 
    "_ms", 
    "_packItemData", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "clans_fmts", 
    "formatField", 
    "makeTooltip", 
    "shared_events", 
    "text_styles", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS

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

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.clanprofile_summaryview_blocklbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.clanprofile_summaryview_statusmsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.globalmapview_statistics10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.globalmapview_statistics6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.globalmapview_statistics8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLIENT_CLAN_RESTRICTIONS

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

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper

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

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, size, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.getDefaultClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem128x128Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem16x16Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem256x256Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem32x32Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem64x64Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem128x128

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem256x256

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem32x32

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem64x64

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener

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

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener.startClanListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener.stopClanListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ClanSearchInfo__initControls", 
    "_populate", 
    "_updateClanEmblem", 
    "_updateDetailedInfo", 
    "_updateSetaledState", 
    "bindDataProvider", 
    "onAccountClanProfileChanged", 
    "onClanEmblem128x128Received", 
    "openClanProfile", 
    "requestData", 
    "sendRequest"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanSearchInfoMeta.ClanSearchInfoMeta", 
    "gui.clans.clan_helpers.ClanListener", 
    "gui.shared.view_helpers.emblems.ClanEmblemsHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._ClanSearchInfo__initControls

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._updateClanEmblem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._updateDetailedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._updateSetaledState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.bindDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.onAccountClanProfileChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, profile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.onClanEmblem128x128Received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.openClanProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.requestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "as_setDataS", 
    "as_setDummyS", 
    "as_setDummyVisibleS", 
    "as_setEmblemS", 
    "as_setInitDataS", 
    "as_setStateDataS", 
    "as_setWaitingVisibleS", 
    "openClanProfile", 
    "requestData", 
    "sendRequest"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setDummyS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setDummyVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setEmblemS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, emblem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setStateDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setWaitingVisibleS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.openClanProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.requestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.sendRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getClanDbIDs", 
    "getComment", 
    "getDataObj", 
    "getDefDataObj", 
    "getRequestType", 
    "isAuthorizationRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getClanDbIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, incomeData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getDefDataObj

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.HeaderItemsTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COMMON", 
    "RATIO", 
    "VALUES", 
    "VALUE_PREFIX"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.MAX_CLAN_MEMBERS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils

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

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.createToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bodyParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.formatEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (coeff2, valueReceiveFunction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.formatFloatPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getAvailableValueStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getAvgDamageBlockedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getEfficiencyPercent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getFormattedWinsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getLabelDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getLabelViewTypeDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, data, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getRecordTooltipDataByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getTotalBattlesHeaderParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData, description, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getValueOrUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getVehicleRecordTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, getValueMethod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.packLditItemData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.packProfileCommonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.packProfileDossierInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "canAcceptsJoinRequests", 
    "getDbID", 
    "hasFreePlaces"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter.canAcceptsJoinRequests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter.getDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter.hasFreePlaces

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter"
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._packItemData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text, description, tooltip, icon)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.formatField

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo - **IMPORTS** -> gui.clans.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setWaitingVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setStateDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setEmblemS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.requestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setDummyS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.openClanProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setDummyVisibleS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfoMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **INHERITS** -> gui.Scaleform.daapi.view.meta.ClanSearchInfoMeta.ClanSearchInfoMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **INHERITS** -> gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **INHERITS** -> gui.shared.view_helpers.emblems.ClanEmblemsHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.requestData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._updateDetailedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._updateClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._ClanSearchInfo__initControls (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.onAccountClanProfileChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.openClanProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo._updateSetaledState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.bindDataProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanSearchInfo.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.packProfileDossierInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getRecordTooltipDataByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.formatFloatPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.createToolTipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getTotalBattlesHeaderParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getLabelViewTypeDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.packLditItemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getVehicleRecordTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getEfficiencyPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getAvgDamageBlockedValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.packProfileCommonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getAvailableValueStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.formatEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getFormattedWinsEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getLabelDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ProfileUtils.getValueOrUnavailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getClanDbIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getRequestType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getComment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getDataObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CreateApplicationCtx.getDefDataObj (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter.getDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter.hasFreePlaces (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo._ClanAdapter.canAcceptsJoinRequests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **INHERITS** -> gui.shared.image_helper.ImageHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem128x128 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem256x256 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.getDefaultClanEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem64x64Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem256x256Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper._ClanEmblemsHelper__makeRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem128x128Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem16x16Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.onClanEmblem32x32Received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem32x32 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanEmblemsHelper.requestClanEmblem64x64 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLIENT_CLAN_RESTRICTIONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.HeaderItemsTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener - **INHERITS** -> gui.clans.interfaces.IClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener.startClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.ClanListener.stopClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.search.ClanSearchInfo.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)