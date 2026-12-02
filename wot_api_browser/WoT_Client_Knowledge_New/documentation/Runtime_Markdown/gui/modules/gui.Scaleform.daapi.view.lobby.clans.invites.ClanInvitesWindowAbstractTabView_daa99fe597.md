# gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView
- **Objects:** 167
- **Updated:** 2026-12-02 11:01:05

## Objects

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/clans/invites/ClanInvitesWindowAbstractTabView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CLANS", 
    "CLAN_INVITE_STATES", 
    "ClanInvitesWindowAbstractTabView", 
    "ClanInvitesWindowAbstractTabViewMeta", 
    "ClanListener", 
    "CoolDownEvent", 
    "CooldownHelper", 
    "RES_ICONS", 
    "WebRequestDataType", 
    "_RefreshBtnStateController", 
    "_ms", 
    "absolute_import", 
    "makeTooltip", 
    "showClanInviteSystemMsg", 
    "weakref"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS.clanprofile_summaryview_blocklbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS.clanprofile_summaryview_statusmsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS.globalmapview_statistics10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS.globalmapview_statistics6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS.globalmapview_statistics8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLAN_INVITE_STATES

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLAN_INVITE_STATES.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLAN_INVITE_STATES"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_ClanInvitesWindowAbstractTabView__removePaginatorHandlers", 
    "_dispose", 
    "_enableRefreshBtn", 
    "_getCurrentPaginator", 
    "_getDefaultFilterName", 
    "_getPaginatorByFilterName", 
    "_getSecondSortFields", 
    "_getViewAlias", 
    "_makeData", 
    "_makeFilters", 
    "_onAttachedToWindow", 
    "_onListItemsUpdated", 
    "_onListUpdated", 
    "_populate", 
    "_sendRefreshRequest", 
    "_sendResetRequest", 
    "_sendShowMoreRequest", 
    "_sendSortRequest", 
    "_showDummyByFilterName", 
    "_updateFiltersState", 
    "clanInfo", 
    "currentFilterName", 
    "filterBy", 
    "formatInvitesCount", 
    "onClanInfoReceived", 
    "onMembersListChanged", 
    "onSortChanged", 
    "paginatorsController", 
    "refreshTable", 
    "resyncClanInfo", 
    "showMore", 
    "showWaiting"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanInvitesWindowAbstractTabViewMeta.ClanInvitesWindowAbstractTabViewMeta", 
    "gui.clans.clan_helpers.ClanListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._ClanInvitesWindowAbstractTabView__removePaginatorHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._enableRefreshBtn

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._getCurrentPaginator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._getDefaultFilterName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._getPaginatorByFilterName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._getSecondSortFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._getViewAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._makeData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._makeFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._onAttachedToWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._onListItemsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paginator, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._onListUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedID, isFullUpdate, isReqInCoolDown, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._sendRefreshRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._sendResetRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paginator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._sendShowMoreRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paginator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._sendSortRequest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paginator, sort)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._showDummyByFilterName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._updateFiltersState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.clanInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.currentFilterName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.filterBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.formatInvitesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paginator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.onClanInfoReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.onMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.onSortChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataProvider, sort)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.paginatorsController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.refreshTable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.resyncClanInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.showMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.showWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, show)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_updateFilterStateS", 
    "filterBy"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabViewMeta.as_updateFilterStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabViewMeta.filterBy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanListener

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanListener.startClanListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanListener.stopClanListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanListener"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CoolDownEvent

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper._cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper._checkCooldowns

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper._handleSetCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper._loadCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper._onCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper.isInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.WebRequestDataType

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

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_RefreshBtnStateController__coolDownRequests", 
    "_onCooldownHandle", 
    "_updateState", 
    "setEnabled", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController._onCooldownHandle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInCooldown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController._updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController.setEnabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController"
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.showClanInviteSystemMsg

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CoolDownEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.WebRequestDataType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **INHERITS** -> gui.Scaleform.daapi.view.meta.ClanInvitesWindowAbstractTabViewMeta.ClanInvitesWindowAbstractTabViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **INHERITS** -> gui.clans.clan_helpers.ClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._sendSortRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.paginatorsController (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._getSecondSortFields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.showWaiting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.filterBy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.onSortChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.onClanInfoReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._sendShowMoreRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._updateFiltersState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._getDefaultFilterName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.formatInvitesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._onListItemsUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.onMembersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._ClanInvitesWindowAbstractTabView__removePaginatorHandlers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._enableRefreshBtn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._showDummyByFilterName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._sendRefreshRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._onAttachedToWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.clanInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._makeFilters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._getCurrentPaginator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._sendResetRequest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._onListUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._makeData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._getPaginatorByFilterName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.resyncClanInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.refreshTable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.showMore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView.currentFilterName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabView._getViewAlias (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLAN_INVITE_STATES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLAN_INVITE_STATES - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLAN_INVITE_STATES.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper._loadCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper._checkCooldowns (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper._onCooldownTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper.isInCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper._cancelCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CooldownHelper._handleSetCoolDown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanListener - **INHERITS** -> gui.clans.interfaces.IClanListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanListener.startClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanListener.stopClanListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesViewWithTable.ClanInvitesViewWithTable (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabViewMeta.filterBy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView.ClanInvitesWindowAbstractTabViewMeta.as_updateFilterStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController.setEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController._updateState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.invites.ClanInvitesWindowAbstractTabView._RefreshBtnStateController._onCooldownHandle (Runtime class dictionary)