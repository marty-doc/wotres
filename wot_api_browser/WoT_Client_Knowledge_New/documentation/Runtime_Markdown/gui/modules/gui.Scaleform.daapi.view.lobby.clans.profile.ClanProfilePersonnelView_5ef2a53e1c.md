# gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView
- **Objects:** 269
- **Updated:** 2026-12-02 11:01:08

## Objects

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/clans/profile/ClanProfilePersonnelView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "BWClanChannelFindCriteria", 
    "CLANS", 
    "CLAN_MEMBER_FLAGS", 
    "ChannelsStorage", 
    "ClanProfilePersonnelView", 
    "ClanProfilePersonnelViewMeta", 
    "ContactConverter", 
    "HeaderItemsTypes", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "MAX_MEMBERS_IN_CLAN", 
    "MessengerStorageDescriptor", 
    "OPEN_CLAN_CHANNEL_ACTION_ID", 
    "OPEN_INVITES_ACTION_ID", 
    "ProfileUtils", 
    "RES", 
    "RES_ICONS", 
    "SYNC_KEYS", 
    "SortableDAAPIDataProvider", 
    "USER_ACTION_ID", 
    "UsersInfoHelper", 
    "UsersStorage", 
    "_CLAN_MEMBERS_SORT_INDEXES", 
    "_ClanMembersDataProvider", 
    "_SORT_IDS", 
    "_UNAVAILABLE_EFFICIENCY_VALUE", 
    "_getAvgStringValue", 
    "_getWeighedAvgStringValue", 
    "_ms", 
    "_packColumn", 
    "_packStat", 
    "absolute_import", 
    "adisp_process", 
    "backport", 
    "clans_fmts", 
    "division", 
    "formatField", 
    "g_messengerEvents", 
    "getAccountDatabaseID", 
    "i18n", 
    "isValueAvailable", 
    "showClanInvitesWindow", 
    "sortByFields", 
    "text_styles", 
    "weightedAvg"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.BWClanChannelFindCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "filter"
  ], 
  "bases": [
    "messenger.proto.interfaces.IEntityFindCriteria"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.BWClanChannelFindCriteria.filter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.BWClanChannelFindCriteria"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.clanprofile_summaryview_blocklbl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.clanprofile_summaryview_statusmsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.globalmapview_statistics10

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.globalmapview_statistics6

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.globalmapview_statistics8

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS"
}

**Additional Topics:** Statistics and Analytics

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLAN_MEMBER_FLAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "COMMANDER", 
    "DIPLOMAT", 
    "JUNIOR", 
    "LEADER", 
    "MAY_ACTIVATE_ORDER", 
    "MAY_CHANGE_COMMANDER", 
    "MAY_CHANGE_ROLE", 
    "MAY_CHANGE_SETTINGS", 
    "MAY_EDIT_RECRUIT_PROFILE", 
    "MAY_EXCHANGE_MONEY", 
    "MAY_HANDLE_INVITES", 
    "MAY_INVITE", 
    "MAY_REMOVE_CLAN", 
    "MAY_REMOVE_MEMBERS", 
    "PRIVATE", 
    "RECRUIT", 
    "RECRUITER", 
    "RESERVIST", 
    "STAFF", 
    "TREASURER", 
    "VICE_LEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ChannelsStorage__channels", 
    "_getCachedData", 
    "_setCachedData", 
    "addChannel", 
    "all", 
    "clear", 
    "getChannel", 
    "getChannelByCriteria", 
    "getChannelsByCriteria", 
    "removeChannel"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.addChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.getChannelByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.getChannelsByCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, criteria)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.removeChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_dispose", 
    "_initHeaderBtnStates", 
    "_updateHeaderState", 
    "channelsStorage", 
    "onAccountClanProfileChanged", 
    "onClanAppsCountReceived", 
    "onHeaderButtonClick", 
    "setClanDossier"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfilePersonnelViewMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView._initHeaderBtnStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView._updateHeaderState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.onAccountClanProfileChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, profile)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.onClanAppsCountReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID, appsCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.onHeaderButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.setClanDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_getMembersDPS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView.ClanProfileBaseView"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelViewMeta.as_getMembersDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelViewMeta"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_colors", 
    "_getColors", 
    "getColor", 
    "getGuiResourceID", 
    "getIcons", 
    "lobbyContext", 
    "makeBaseUserProps", 
    "makeIconTag", 
    "makeVO", 
    "settingsCore"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter._getColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.getColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags, isOnline)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.getGuiResourceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags, note)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.makeBaseUserProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.makeIconTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.makeVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.HeaderItemsTypes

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MAX_MEMBERS_IN_CLAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

100

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MessengerStorageDescriptor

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MessengerStorageDescriptor"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.OPEN_CLAN_CHANNEL_ACTION_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

openClanChannel

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.OPEN_INVITES_ACTION_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

openInvites

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.createToolTipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bodyParamsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.formatEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (coeff2, valueReceiveFunction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.formatFloatPercent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getAvailableValueStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getAvgDamageBlockedValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getEfficiencyPercent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getFormattedWinsEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getLabelDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getLabelViewTypeDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (label, data, viewType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getRecordTooltipDataByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getTotalBattlesHeaderParam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData, description, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getValueOrUnavailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getVehicleRecordTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, getValueMethod)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.packLditItemData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.packProfileCommonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (targetData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.packProfileDossierInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, targetData, accountDossier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SYNC_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "APPS", 
    "CLAN_INFO", 
    "INVITES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.getSelectedIdxHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pyRequestItemAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pyRequestItemRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, startIndex, endIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.sortOnHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fieldName, options)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.USER_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.buildGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getContact

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserDataWithStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserRating

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, igrType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.onUserClanAbbrevsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, abbrevs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.onUserRatingsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ratings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.syncUsersInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage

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

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_ClanMembersDataProvider__getMemberAwgExp", 
    "_ClanMembersDataProvider__getMemberBattlesCount", 
    "_ClanMembersDataProvider__getMemberBattlesPerformance", 
    "_ClanMembersDataProvider__getMemberDaysInClan", 
    "_ClanMembersDataProvider__getMemberName", 
    "_ClanMembersDataProvider__getMemberRating", 
    "_ClanMembersDataProvider__getMemberRole", 
    "_ClanMembersDataProvider__me_onClanMembersListChanged", 
    "_ClanMembersDataProvider__me_onUserActionReceived", 
    "_ClanMembersDataProvider__me_onUserStatusUpdated", 
    "_ClanMembersDataProvider__sortingMethod", 
    "_dispose", 
    "_makeVO", 
    "buildList", 
    "clear", 
    "collection", 
    "emptyItem", 
    "fini", 
    "getAvgBattlesCount", 
    "getAvgGlobalRating", 
    "getAvgPerformanceBattles", 
    "getAvgXp", 
    "getSelectedIdx", 
    "getVO", 
    "onUserNamesReceived", 
    "pyGetSelectedIdx", 
    "pySortOn", 
    "refreshItem", 
    "setFlashObject", 
    "setSelectedID", 
    "sortedCollection", 
    "usersStorage"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider", 
    "gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper"
  ]
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberAwgExp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberBattlesPerformance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberDaysInClan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__me_onClanMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, contact, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__me_onUserStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__sortingMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, field)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.collection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgGlobalRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgPerformanceBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgXp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.onUserNamesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.pyGetSelectedIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.pySortOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fields, order)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.refreshItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache, clanDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.setFlashObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.setSelectedID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.sortedCollection

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider"
}

**Additional Topics:** Clans and Team Play

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._SORT_IDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AWG_XP", 
    "BATTLES_COUNT", 
    "BATTLES_PERFORMANCE", 
    "DAYS_IN_CLAN", 
    "POST", 
    "RATING", 
    "USER_NAME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._UNAVAILABLE_EFFICIENCY_VALUE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._getAvgStringValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._getWeighedAvgStringValue

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._packColumn

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._packStat

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (description, tooltip, icon, isEnabled, text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.formatField

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.getAccountDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.isValueAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (getter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.showClanInvitesWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.sortByFields

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.weightedAvg

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView - **IMPORTS** -> gui.clans.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.getColor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.getGuiResourceID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.makeIconTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.getIcons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter._getColors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ContactConverter.makeBaseUserProps (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.packProfileDossierInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getRecordTooltipDataByVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.formatFloatPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.createToolTipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getTotalBattlesHeaderParam (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getLabelViewTypeDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.packLditItemData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getVehicleRecordTooltipData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getEfficiencyPercent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getAvgDamageBlockedValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.packProfileCommonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getAvailableValueStr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.formatEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getFormattedWinsEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getLabelDataObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ProfileUtils.getValueOrUnavailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelViewMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfileBaseView.ClanProfileBaseView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelViewMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelViewMeta.as_getMembersDPS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.BWClanChannelFindCriteria - **INHERITS** -> messenger.proto.interfaces.IEntityFindCriteria (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.BWClanChannelFindCriteria - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.BWClanChannelFindCriteria.filter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLAN_MEMBER_FLAGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.SortableDAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **INHERITS** -> gui.shared.view_helpers.UsersInfoHelper.UsersInfoHelper (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__me_onClanMembersListChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.setFlashObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__me_onUserStatusUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberAwgExp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__me_onUserActionReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.buildList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberDaysInClan (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.setSelectedID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgGlobalRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberBattlesPerformance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.collection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgXp (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__sortingMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.onUserNamesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.refreshItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.emptyItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider.getAvgPerformanceBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._ClanMembersDataProvider._ClanMembersDataProvider__getMemberRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SYNC_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.addChannel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.getChannelByCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.getChannel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.removeChannel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ChannelsStorage.getChannelsByCriteria (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MessengerStorageDescriptor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.MessengerStorageDescriptor.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.reduce (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getGroupsDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.removeUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.isGroupEmpty (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._getServerRevKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.removeTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.markAsBreaker (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.setOpenedGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.setUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.setClanMembersList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.clearBreakers (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.isClanMember (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getUserGuiType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._getCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage._setCachedData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.addUser (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.switch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.isGroupExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersStorage.addEmptyGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider - **INHERITS** -> gui.Scaleform.framework.entities.DAAPIDataProvider.DAAPIDataProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pyGetSelectedIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.sortedCollection (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pyRequestItemRange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pySortOn (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.pyRequestItemAt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.getSelectedIdxHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.SortableDAAPIDataProvider.sortOnHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.onUserClanAbbrevsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.onUserRatingsReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserDataWithStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.syncUsersInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.onUserNamesReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserRegionCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserClanAbbrev (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserTags (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.buildGuiUserData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getGuiUserRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getUserRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.UsersInfoHelper.getContact (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.HeaderItemsTypes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView - **INHERITS** -> gui.Scaleform.daapi.view.meta.ClanProfilePersonnelViewMeta.ClanProfilePersonnelViewMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.onAccountClanProfileChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.onHeaderButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView._initHeaderBtnStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.onClanAppsCountReceived (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView._updateHeaderState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.ClanProfilePersonnelView.setClanDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.clanprofile_summaryview_statusmsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.globalmapview_statistics8 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.globalmapview_statistics10 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.globalmapview_statistics6 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView.CLANS.clanprofile_summaryview_blocklbl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.clans.profile.ClanProfilePersonnelView._SORT_IDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)