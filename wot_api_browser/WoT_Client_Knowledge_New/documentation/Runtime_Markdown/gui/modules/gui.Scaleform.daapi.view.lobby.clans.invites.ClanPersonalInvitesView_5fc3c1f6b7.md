# gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView
- **Objects:** 269
- **Updated:** 2026-12-02 11:01:06

## Objects

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanPersonalInvitesView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "CLANS", 
    "CLAN_INVITE_STATES", 
    "ClanCommonData", 
    "ClanInvitesAbstractDataProvider", 
    "ClanListener", 
    "ClanPersonalInvitesPaginator", 
    "ClanPersonalInvitesView", 
    "ClanPersonalInvitesViewMeta", 
    "CoolDownEvent", 
    "CooldownHelper", 
    "IWebController", 
    "PersonalInvitesDataProvider", 
    "RES_ICONS", 
    "WebRequestDataType", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "escape", 
    "formatField", 
    "formatters", 
    "getPlayerDatabaseID", 
    "isValueAvailable", 
    "makeTooltip", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS.clanprofile_summaryview_blocklbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS.clanprofile_summaryview_statusmsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS.globalmapview_statistics10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS.globalmapview_statistics6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS.globalmapview_statistics8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLAN_INVITE_STATES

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLAN_INVITE_STATES.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLAN_INVITE_STATES"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "fromClanPersonalInviteWrapper", 
    "fromClanSearchData", 
    "getAbbrev", 
    "getAvgExp", 
    "getBattlesCount", 
    "getDbID", 
    "getFullName", 
    "getLeaderDbID", 
    "getMotto", 
    "getName", 
    "getRating", 
    "getWinsRatio", 
    "isActive"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.fromClanPersonalInviteWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.fromClanSearchData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getAvgExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getFullName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getLeaderDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getMotto

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getWinsRatio

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_ClanInvitesAbstractDataProvider__formatActiveStateString", 
    "_buildExtraData", 
    "_isDataRow", 
    "_makeInviteStateString", 
    "_makeTooltip", 
    "_makeVO", 
    "allowActions", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getExtraData", 
    "getSelectedIdx", 
    "getVO", 
    "getVOByDbID", 
    "invalidateItems", 
    "isActionsAllowed", 
    "itemsCount", 
    "proxy", 
    "pyGetSelectedIdx", 
    "pySortOn", 
    "rebuildList", 
    "refreshItems", 
    "setSelectedID", 
    "sortedCollection"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider._ClanInvitesAbstractDataProvider__formatActiveStateString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider._buildExtraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, prevExtra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider._isDataRow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider._makeInviteStateString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider._makeTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, body)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider._makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.allowActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, allowed)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.getExtraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.getSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.getVOByDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.invalidateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.isActionsAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.itemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.rebuildList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.refreshItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanListener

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanListener.startClanListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanListener.stopClanListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_ClanPersonalInvitesPaginator__getSlice", 
    "_ClanPersonalInvitesPaginator__rebuildMapping", 
    "_ClanPersonalInvitesPaginator__requestInvites", 
    "_ClanPersonalInvitesPaginator__sendADListRequest", 
    "_ClanPersonalInvitesPaginator__sendADRequest", 
    "_ClanPersonalInvitesPaginator__updateInvitesStatus", 
    "_request", 
    "accept", 
    "canMoveLeft", 
    "canMoveRight", 
    "decline", 
    "declineList", 
    "getInviteByDbID", 
    "getLastResult", 
    "getLastSort", 
    "getLastStatus", 
    "getStatuses", 
    "getTotalCount", 
    "isInProgress", 
    "isSynced", 
    "markAsUnSynced", 
    "onUserNamesReceived", 
    "refresh", 
    "setStatuses", 
    "sort"
  ], 
  "bases": [
    "gui.shared.utils.ListPaginator.ListPaginator", 
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__getSlice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offset, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__rebuildMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__requestInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__sendADListRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__sendADRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__updateInvitesStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteIDs, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.accept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.canMoveLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.canMoveRight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.decline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.declineList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.getInviteByDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.getLastResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.getLastSort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.getLastStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.getStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.isInProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.isSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.markAsUnSynced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.refresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.setStatuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, statuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.sort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sort)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_createSearchDP", 
    "_dispose", 
    "_enableRefreshBtn", 
    "_getSecondSortFields", 
    "_makeHeaders", 
    "_onAttachedToWindow", 
    "_onCooldownHandle", 
    "_onListItemsUpdated", 
    "_onListUpdated", 
    "_populate", 
    "_updateDeclineSelectedGroup", 
    "_updateDeclineSelectedText", 
    "acceptInvite", 
    "declineAllSelectedInvites", 
    "declineInvite", 
    "onAccountInvitesReceived", 
    "onSortChanged", 
    "refreshTable", 
    "setInviteSelected", 
    "setSelectAllInvitesCheckBoxSelected", 
    "showMore", 
    "showWaiting"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanPersonalInvitesViewMeta.ClanPersonalInvitesViewMeta", 
    "gui.clans.clan_helpers.ClanListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._createSearchDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._enableRefreshBtn

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._getSecondSortFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._makeHeaders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._onAttachedToWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._onCooldownHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInCooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._onListItemsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paginator, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._onListUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedID, isFullUpdate, isReqInCoolDown, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._updateDeclineSelectedGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._updateDeclineSelectedText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.acceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.declineAllSelectedInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.declineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.onAccountInvitesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invites)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.onSortChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider, sort)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.refreshTable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.setInviteSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.setSelectAllInvitesCheckBoxSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.showMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.showWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "acceptInvite", 
    "as_setDeclineAllSelectedInvitesStateS", 
    "as_setSelectAllCheckboxStateS", 
    "declineAllSelectedInvites", 
    "declineInvite", 
    "setInviteSelected", 
    "setSelectAllInvitesCheckBoxSelected"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.acceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.as_setDeclineAllSelectedInvitesStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.as_setSelectAllCheckboxStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selected, visible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.declineAllSelectedInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.declineInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.setInviteSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.setSelectAllInvitesCheckBoxSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CoolDownEvent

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper._cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper._checkCooldowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper._handleSetCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper._loadCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper._onCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PersonalInvitesDataProvider__buildActionsSection", 
    "_buildExtraData", 
    "_invalidateSelectedCount", 
    "_makeRequestTooltip", 
    "_makeVO", 
    "areAllSelected", 
    "buildList", 
    "clansCtrl", 
    "getCheckedIDs", 
    "getStatusByDbID", 
    "invalidateItems", 
    "refreshItems", 
    "selectedCount", 
    "setCheckedID", 
    "setSelectAll"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider._PersonalInvitesDataProvider__buildActionsSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider._buildExtraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, prevExtra)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider._invalidateSelectedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider._makeRequestTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider._makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.areAllSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.getCheckedIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.getStatusByDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.invalidateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.refreshItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.selectedCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.setCheckedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, checked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.setSelectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, select)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Social Features and Communication

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.WebRequestDataType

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.escape

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.formatField

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.isValueAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (getter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.invalidate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.addListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getAccountProfile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.requestUsers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getClanCommonData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getClanDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.isLoggedOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.sendRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.login (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.removeListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getLimits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.resyncLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getWebRequester (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.changeState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getStateID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.onStateUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.itemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.invalidateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.refreshItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.proxy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.getVOByDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.allowActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider._ClanInvitesAbstractDataProvider__formatActiveStateString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider._isDataRow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider._makeInviteStateString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.getExtraData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider._makeTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.isActionsAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider._buildExtraData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanInvitesAbstractDataProvider.rebuildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLAN_INVITE_STATES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLAN_INVITE_STATES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.setInviteSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.declineInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.as_setDeclineAllSelectedInvitesStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.as_setSelectAllCheckboxStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.acceptInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.declineAllSelectedInvites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesViewMeta.setSelectAllInvitesCheckBoxSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView - **IMPORTS** -> gui.clans.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **INHERITS** -> gui.Scaleform.daapi.view.meta.ClanPersonalInvitesViewMeta.ClanPersonalInvitesViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **INHERITS** -> gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._onAttachedToWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._getSecondSortFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.declineInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.showMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.onSortChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.acceptInvite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._createSearchDP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.setSelectAllInvitesCheckBoxSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._makeHeaders (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.setInviteSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._updateDeclineSelectedText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._onListUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._updateDeclineSelectedGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._onListItemsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.refreshTable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._enableRefreshBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.declineAllSelectedInvites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView._onCooldownHandle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesView.onAccountInvitesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getAvgExp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.fromClanSearchData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getMotto (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getWinsRatio (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.fromClanPersonalInviteWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getFullName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanCommonData.getLeaderDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **INHERITS** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesAbstractDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider._PersonalInvitesDataProvider__buildActionsSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.setCheckedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.selectedCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.refreshItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.areAllSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider._invalidateSelectedCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider._makeRequestTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.getStatusByDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.setSelectAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.getCheckedIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider.invalidateItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.PersonalInvitesDataProvider._buildExtraData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CoolDownEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper._loadCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper._checkCooldowns (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper._onCooldownTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper.isInCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper._cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CooldownHelper._handleSetCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanListener - **INHERITS** -> gui.clans.interfaces.IClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanListener.startClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanListener.stopClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **INHERITS** -> gui.shared.utils.ListPaginator.ListPaginator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **INHERITS** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.sort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.decline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.canMoveLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__getSlice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__requestInvites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__rebuildMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.accept (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.onUserNamesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.getTotalCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.getLastSort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.isSynced (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.getInviteByDbID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.getLastResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.declineList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.markAsUnSynced (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.isInProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__sendADListRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__sendADRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.refresh (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.getLastStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.getStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.canMoveRight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator._ClanPersonalInvitesPaginator__updateInvitesStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView.ClanPersonalInvitesPaginator.setStatuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanPersonalInvitesView - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)