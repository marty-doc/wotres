# messenger.gui.Scaleform.view.lobby.SearchContactView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.view.lobby.SearchContactView
- **Objects:** 47
- **Updated:** 2026-12-02 11:21:52

## Objects

### messenger.gui.Scaleform.view.lobby.SearchContactView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/view/lobby/SearchContactView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ACCOUNT_NAME_MAX_CHARS_LENGTH", 
    "ACCOUNT_NAME_MIN_CHARS_LENGTH", 
    "EVENT_BUS_SCOPE", 
    "ISearchHandler", 
    "MESSENGER", 
    "PROTO_TYPE", 
    "SearchContactView", 
    "SearchContactViewMeta", 
    "SearchUsersDataProvider", 
    "absolute_import", 
    "getRequestCoolDown", 
    "i18n", 
    "proto_getter"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.ACCOUNT_NAME_MAX_CHARS_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

24

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.ACCOUNT_NAME_MIN_CHARS_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.EVENT_BUS_SCOPE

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

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onExcludeFromSearch", 
    "onSearchComplete", 
    "onSearchFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler.onExcludeFromSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler.onSearchComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler.onSearchFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1328, 
  "attribute_names": [
    "BATTLE_HISTORY_DOWNMESSAGE", 
    "BATTLE_HISTORY_HEADER", 
    "BATTLE_HISTORY_LATESTMESSAGE", 
    "BATTLE_HISTORY_TITLE", 
    "BATTLE_HISTORY_UPMESSAGE", 
    "BATTLE_RECEIVERS_CHATISLOCKED", 
    "BATTLE_RECEIVERS_CHATISLOCKEDCOUNTRYCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDOTHERCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDPARENTALCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDTOOLTIP", 
    "BATTLE_RECEIVERS_COMMON", 
    "BATTLE_RECEIVERS_SQUAD", 
    "BATTLE_RECEIVERS_TEAM", 
    "BATTLE_TOOLTIPS_CANCEL", 
    "BATTLE_TOOLTIPS_CHANGERECEIVER", 
    "BATTLE_TOOLTIPS_DEFAULT", 
    "BATTLE_TOOLTIPS_DURINGCHAT", 
    "BATTLE_TOOLTIPS_MUTEPLAYER", 
    "BATTLE_TOOLTIPS_SEND", 
    "BATTLE_TOOLTIPS_STARTCHAT", 
    "BATTLE_TOOLTIPS_TOXICMESSAGE", 
    "BATTLE_TOOLTIPS_USINGCHAT", 
    "BATTLE_TOOLTIPS_WITHSQUAD", 
    "BATTLE_UNKNOWN_ALLY", 
    "BATTLE_UNKNOWN_ENEMY", 
    "CHAT_ACTION_BROADCAST_BATTLE_MESSAGE", 
    "CHAT_ACTION_BROADCAST_UNIT_MESSAGE", 
    "CHAT_ACTION_ENUM", 
    "CHAT_ACTION_FIND_USERS_BY_NAME", 
    "CHAT_ACTION_GET_VOIP_CREDENTIALS", 
    "CHAT_ERROR_CANNOT_BAN_ONESELF", 
    "CHAT_ERROR_ENUM", 
    "CHAT_ERROR_GENERIC_ERROR", 
    "CHAT_ERROR_IS_BUSY", 
    "CHAT_ERROR_NOT_ALLOWED", 
    "CHAT_ERROR_NOT_READY", 
    "CHAT_ERROR_USER_NOT_FOUND", 
    "CHAT_ERROR_WRONG_ARGS", 
    "CHAT_KOREAMESSAGE_CURFEW", 
    "CHAT_KOREAMESSAGE_DAILYLIMIT", 
    "CHAT_KOREAMESSAGE_WEEKLYLIMIT", 
    "CHAT_PARENTCONTROLMESSAGE_TIMELIMIT", 
    "CHAT_PERSONALMESSAGE_WARNINGBODY", 
    "CHAT_PERSONALMESSAGE_WARNINGHEAD", 
    "CHAT_POSTBATTLESHARING_LABEL", 
    "CHAT_TOXICMESSAGES_BLOCKEDMESSAGE", 
    "CLIENT_ACTION_ADD_FRIEND", 
    "CLIENT_ACTION_ADD_GROUP", 
    "CLIENT_ACTION_ADD_IGNORED", 
    "CLIENT_ACTION_APPROVE_FRIENDSHIP", 
    "CLIENT_ACTION_CANCEL_FRIENDSHIP", 
    "CLIENT_ACTION_CHANGE_GROUP", 
    "CLIENT_ACTION_CREATE_USER_ROOM", 
    "CLIENT_ACTION_ENUM", 
    "CLIENT_ACTION_FIND_USERS_BY_PREFIX", 
    "CLIENT_ACTION_JOIN_USER_ROOM", 
    "CLIENT_ACTION_LEAVE_USER_ROOM", 
    "CLIENT_ACTION_REMOVE_FRIEND", 
    "CLIENT_ACTION_REMOVE_IGNORED", 
    "CLIENT_ACTION_REMOVE_NOTE", 
    "CLIENT_ACTION_RQ_FRIENDSHIP", 
    "CLIENT_ACTION_RQ_HISTORY", 
    "CLIENT_ACTION_SEARCH_USER_ROOM", 
    "CLIENT_ACTION_SEND_MESSAGE", 
    "CLIENT_ACTION_SET_MUTE", 
    "CLIENT_ACTION_SET_NOTE", 
    "CLIENT_ACTION_UNSET_MUTE", 
    "CLIENT_BATTLE_ROYALE_SQUAD_DISABLEVOIP", 
    "CLIENT_COMMENDATIONS_COMMS_MUTUAL", 
    "CLIENT_COMMENDATIONS_COMMS_RECEIVED", 
    "CLIENT_COMMENDATIONS_COMMS_SENT", 
    "CLIENT_COMP7_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_ALLIES", 
    "CLIENT_DYNSQUAD_CREATED_ENEMIES", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_USER", 
    "CLIENT_DYNSQUAD_INVITERECEIVED", 
    "CLIENT_DYNSQUAD_INVITERECEIVED_ANONYMIZED", 
    "CLIENT_DYNSQUAD_INVITESENT", 
    "CLIENT_ERRORS_COMMANDINCOOLDOWN_SUSPENDEDTEXT", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN_WO_PERIOD", 
    "CLIENT_ERROR_BROADCASTINCOOLDOWN", 
    "CLIENT_ERROR_CHANNEL_ENUM", 
    "CLIENT_ERROR_CHANNEL_LIMIT_REACHED", 
    "CLIENT_ERROR_CHANNEL_NAME_ALREADY_EXISTS", 
    "CLIENT_ERROR_CHANNEL_NAME_EMPTY", 
    "CLIENT_ERROR_CHANNEL_NAME_INVALID", 
    "CLIENT_ERROR_CHANNEL_PASSWORDS_NOT_EQUALS", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_EMPTY", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_INVALID", 
    "CLIENT_ERROR_CHANNEL_RETYPE_EMPTY", 
    "CLIENT_ERROR_CHANNEL_RETYPE_INVALID", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_LIMITED", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_UNLIMITED", 
    "CLIENT_ERROR_COMMAND_GENERIC_ERROR", 
    "CLIENT_ERROR_COMMAND_IN_COOLDOWN_WO_NAME", 
    "CLIENT_ERROR_COMMAND_NOT_SUPPORTED", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_PERIOD", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_TYPE", 
    "CLIENT_ERROR_COMMAND_WRONG_PLAYER_NAME", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_CONTACT_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ENUM", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_APPROVED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_CANCELED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_RQ_PROCESS", 
    "CLIENT_ERROR_CONTACT_GROUP_EMPTY", 
    "CLIENT_ERROR_CONTACT_GROUP_EXISTS", 
    "CLIENT_ERROR_CONTACT_GROUP_INVALID_NAME", 
    "CLIENT_ERROR_CONTACT_GROUP_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_MUTED_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_NOTE_EMPTY", 
    "CLIENT_ERROR_CONTACT_NOTE_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_LIMIT_CHANNEL_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_ENUM", 
    "CLIENT_ERROR_LIMIT_GROUP_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_MAX_BLOCK_ITEMS", 
    "CLIENT_ERROR_LIMIT_MAX_GROUP", 
    "CLIENT_ERROR_LIMIT_MAX_ROSTER_ITEMS", 
    "CLIENT_ERROR_LIMIT_NOTE_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_PWD_INVALID_LENGTH", 
    "CLIENT_ERROR_SHARED_DBID_INVALID", 
    "CLIENT_ERROR_SHARED_ENUM", 
    "CLIENT_ERROR_SHARED_GENERIC", 
    "CLIENT_ERROR_SHARED_LOCKED", 
    "CLIENT_ERROR_SHARED_NAME_EMPTY", 
    "CLIENT_ERROR_SHARED_NAME_INVALID", 
    "CLIENT_ERROR_SHARED_NOT_CONNECTED", 
    "CLIENT_ERROR_SHARED_NOT_SUPPORTED", 
    "CLIENT_ERROR_SHARED_TRY_LATER", 
    "CLIENT_ERROR_SHARED_WAITING_BEFORE_START", 
    "CLIENT_ERROR_SHARED_WRONG_ARGS", 
    "CLIENT_INFORMATION_ADDTOFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_EMPTYSEARCHRESULT_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_SETMUTED_MESSAGE", 
    "CLIENT_INFORMATION_UNSETMUTED_MESSAGE", 
    "CLIENT_WARNING_AFKWARNING_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_TITLE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_TITLE", 
    "COMMAND_ACCEPTINVITE", 
    "COMMAND_ADDFRIEND", 
    "COMMAND_ADDIGNORED", 
    "COMMAND_BROADCAST", 
    "COMMAND_CREATECHATCHANNEL", 
    "COMMAND_CREATEINVITE", 
    "COMMAND_CREATEPRIVATE", 
    "COMMAND_FINDCHATCHANNELS", 
    "COMMAND_FINDUSER", 
    "COMMAND_GETACTIVEINVITES", 
    "COMMAND_GETARCHIVEINVITES", 
    "COMMAND_GETMEMBERSCOUNT", 
    "COMMAND_LEAVECHATCHANNEL", 
    "COMMAND_REJECTINVITE", 
    "COMMAND_REMOVEFRIEND", 
    "COMMAND_REMOVEIGNORED", 
    "COMMAND_REQUESTCHATCHANNELMEMBERS", 
    "COMMAND_REQUESTSYSTEMCHATCHANNELS", 
    "COMMAND_SETMUTED", 
    "COMMAND_SUCCESS_ENUM", 
    "COMMAND_SUCCESS_USERBAN", 
    "COMMAND_SUCCESS_USERUNBAN", 
    "COMMAND_UNSETMUTED", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_MANAGEGROUPVIEW_TOOLTIPS_INPUT", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_SEARCH_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_SEARCH_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_SEARCHCREDENTIALS_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_SEARCHDISABLED_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_ADDGROUP_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_ADDGROUP_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_EXTERNALSEARCH_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_EXTERNALSEARCH_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_SEARCH_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_SEARCH_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_SETTINGS_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_SETTINGS_HEADER", 
    "CONTACTS_TOOLTIPS_SEARCHINPUT_CREDENTIALS", 
    "CUSTOM_CLIENT_ACTION_ADMIN_CHAT_COMMAND", 
    "DIALOGS_BSCHANNEL_CONTEXT_KICKPLAYER", 
    "DIALOGS_CHANNELS_BUTTONS_CLOSE", 
    "DIALOGS_CHANNELS_BUTTONS_CREATE", 
    "DIALOGS_CHANNELS_BUTTONS_SEARCHANDJOIN", 
    "DIALOGS_CHANNELS_TITLE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_BUTTONS_CONNECT", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_ERRORS_INVALIDPASSWORD_MESSAGE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_ERRORS_INVALIDPASSWORD_TITLE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_INFO", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_PASSWORD", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_WARRNING", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_TITLE", 
    "DIALOGS_CONTACTS_BUTTONS_CLOSE", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOCLAN", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOFRIENDS", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOIGNORED", 
    "DIALOGS_CONTACTS_CONTACT_COPYTOCLIPBORAD", 
    "DIALOGS_CONTACTS_CONTACT_CREATEPRIVATECHANNEL", 
    "DIALOGS_CONTACTS_CONTACT_MONEYTRANSFER", 
    "DIALOGS_CONTACTS_CONTACT_REMOVEFROMFRIENDS", 
    "DIALOGS_CONTACTS_CONTACT_REMOVEFROMIGNORED", 
    "DIALOGS_CONTACTS_CONTACT_USERINFO", 
    "DIALOGS_CONTACTS_GROUP_SORTBYNAME", 
    "DIALOGS_CONTACTS_GROUP_SORTBYSTATUS", 
    "DIALOGS_CONTACTS_TITLE", 
    "DIALOGS_CONTACTS_TREE_CLAN", 
    "DIALOGS_CONTACTS_TREE_FRIENDS", 
    "DIALOGS_CONTACTS_TREE_FRIENDSHIP_REQUEST", 
    "DIALOGS_CONTACTS_TREE_IGNORED", 
    "DIALOGS_CONTACTS_TREE_MUTED", 
    "DIALOGS_CREATECHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_CREATECHANNEL_BUTTONS_CREATE", 
    "DIALOGS_CREATECHANNEL_LABELS_AUTONAME", 
    "DIALOGS_CREATECHANNEL_LABELS_FILLPASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_NAME", 
    "DIALOGS_CREATECHANNEL_LABELS_PASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_RETYPEPASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_USEPASSWORD", 
    "DIALOGS_CREATECHANNEL_TITLE", 
    "DIALOGS_EVENTSQUAD_VEHICLE", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFY", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFYMULTITEAM", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFYRANGE", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_DOMINATION_MAX", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_DOMINATION_MIN", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_STEELHUNTING", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES_DOMINATION", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES_STEELHUNTING", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_JOIN", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_SEARCH", 
    "DIALOGS_SEARCHCHANNEL_LABELS_RESULT", 
    "DIALOGS_SEARCHCHANNEL_LABELS_SEARCH", 
    "DIALOGS_SEARCHCHANNEL_TITLE", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_ADDTOFRIENDS", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_ADDTOIGNORED", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_CLOSE", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_SEARCH", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_USERINFO", 
    "DIALOGS_SEARCHCONTACT_LABELS_RESULT", 
    "DIALOGS_SEARCHCONTACT_LABELS_SEARCH", 
    "DIALOGS_SEARCHCONTACT_TITLE", 
    "DIALOGS_SERVICECHANNEL_TITLE", 
    "DIALOGS_SIMPLESQUAD_EPICBATTLE_VEHICLERESTRICTION", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_BATTLEROYALEHINT", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_EPICBATTLEFORMATIONRESTRICTION", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_EVENTFORMATIONRESTRICTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.chat_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.chat_error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.client_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.client_error_channel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.client_error_contact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.client_error_limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.client_error_shared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.command_success

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.currencyUpdateSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operationName, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.listview_emptylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.personalMissionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.server_error_user_room_creation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.PROTO_TYPE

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

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SearchContactView__handleSetSearchCoolDown", 
    "_dispose", 
    "_getInitDataObject", 
    "_populate", 
    "onSearchComplete", 
    "onSearchFailed", 
    "proto", 
    "search"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta", 
    "messenger.proto.interfaces.ISearchHandler"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView._SearchContactView__handleSetSearchCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView._getInitDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView.onSearchComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView.onSearchFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView.search

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "as_getSearchDPS", 
    "as_setSearchDisabledS", 
    "as_setSearchResultTextS", 
    "search"
  ], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta.as_getSearchDPS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta.as_setSearchDisabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, coolDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta.as_setSearchResultTextS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta.search

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SearchUsersDataProvider__onUserActionReceived", 
    "_SearchUsersDataProvider__onUserStatusUpdated", 
    "_SearchUsersDataProvider__updateUserInSearch", 
    "_getSearchSortKey", 
    "buildList", 
    "emptyItem", 
    "fini", 
    "init"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider._SearchUsersDataProvider__onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider._SearchUsersDataProvider__onUserStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider._SearchUsersDataProvider__updateUserInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider._getSearchSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider.init

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.getRequestCoolDown

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (scopeID, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.proto_getter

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

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.SearchContactView.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.SearchContactView.proto_getter"
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider - **INHERITS** -> messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider._SearchUsersDataProvider__updateUserInSearch (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider._getSearchSortKey (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider._SearchUsersDataProvider__onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider.fini (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider.init (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider.emptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchUsersDataProvider._SearchUsersDataProvider__onUserStatusUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta - **INHERITS** -> messenger.gui.Scaleform.view.lobby.BaseContactView.BaseContactView (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta.search (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta.as_setSearchDisabledS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta.as_getSearchDPS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactViewMeta.as_setSearchResultTextS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler.onSearchComplete (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler.onExcludeFromSearch (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.ISearchHandler.onSearchFailed (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.client_action (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.chat_action (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.chat_error (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.command_success (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView - **INHERITS** -> messenger.gui.Scaleform.meta.SearchContactViewMeta.SearchContactViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView - **INHERITS** -> messenger.proto.interfaces.ISearchHandler (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView._getInitDataObject (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView.search (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView.onSearchFailed (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView._SearchContactView__handleSetSearchCoolDown (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.SearchContactView.onSearchComplete (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.SearchContactView.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SearchContactView - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.SearchContactView.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SearchContactView.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.SearchContactView.proto_getter - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.SearchContactView.proto_getter.get (Runtime class dictionary)