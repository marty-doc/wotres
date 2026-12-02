# messenger.proto.xmpp.errors

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.errors
- **Objects:** 69
- **Updated:** 2026-12-02 11:22:00

## Objects

### messenger.proto.xmpp.errors

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/errors.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "CLIENT_ACTION_ID", 
    "CLIENT_ERROR_ID", 
    "ClientActionError", 
    "ClientChannelError", 
    "ClientContactError", 
    "ClientIntLimitError", 
    "DEF_STANZA_ERROR_CONDITION", 
    "I18N_MESSENGER", 
    "IChatError", 
    "IQHandler", 
    "ProxyHandler", 
    "ServerActionError", 
    "ServerUserRoomCreationError", 
    "StanzaConditionError", 
    "StanzaErrorExtension", 
    "WgErrorExtension", 
    "_ChannelErrorID", 
    "_ContactErrorID", 
    "_LimitErrorID", 
    "_UserRoomCreationErrorID", 
    "absolute_import", 
    "createChatBanError", 
    "createServerActionIQError", 
    "createServerActionMessageError", 
    "createServerActionPresenceError", 
    "createServerIQError", 
    "createServerMessageError", 
    "createServerPresenceError", 
    "createServerUserRoomCreationIQError", 
    "i18n", 
    "shared_errors", 
    "time_utils", 
    "xmpp_constants"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.CLIENT_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ADD_FRIEND", 
    "ADD_GROUP", 
    "ADD_IGNORED", 
    "APPROVE_FRIENDSHIP", 
    "CANCEL_FRIENDSHIP", 
    "CHANGE_GROUP", 
    "CREATE_USER_ROOM", 
    "FIND_USERS_BY_PREFIX", 
    "JOIN_CLAN_ROOM", 
    "JOIN_USER_ROOM", 
    "LEAVE_USER_ROOM", 
    "REMOVE_FRIEND", 
    "REMOVE_IGNORED", 
    "REMOVE_NOTE", 
    "RQ_FRIENDSHIP", 
    "RQ_HISTORY", 
    "SEARCH_USER_ROOM", 
    "SEND_MESSAGE", 
    "SET_MUTE", 
    "SET_NOTE", 
    "UNSET_MUTE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.CLIENT_ERROR_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COOLDOWN", 
    "DBID_INVALID", 
    "GENERIC", 
    "LOCKED", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "NOT_CONNECTED", 
    "NOT_SUPPORTED", 
    "WAITING_BEFORE_START", 
    "WRONG_ARGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.ClientActionError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_action", 
    "createAction", 
    "getActionID", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.ClientActionError.createAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.ClientActionError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.ClientActionError.getActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.ClientActionError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.ClientActionError.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.ClientActionError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.ClientChannelError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.ClientChannelError.createError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.ClientChannelError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.ClientContactError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.errors.ClientContactError.createError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.ClientContactError"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.errors.ClientIntLimitError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "createError"
  ], 
  "bases": [
    "messenger.proto.shared_errors.ClientError"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.ClientIntLimitError.createError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.ClientIntLimitError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.DEF_STANZA_ERROR_CONDITION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

undefined-condition

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.I18N_MESSENGER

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

### messenger.proto.xmpp.errors.I18N_MESSENGER.chat_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.I18N_MESSENGER.chat_error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.I18N_MESSENGER.client_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_channel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_contact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_shared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.I18N_MESSENGER.command_success

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.I18N_MESSENGER.currencyUpdateSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operationName, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### messenger.proto.xmpp.errors.I18N_MESSENGER.listview_emptylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.xmpp.errors.I18N_MESSENGER.personalMissionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER"
}

**Additional Topics:** Missions and Objectives, Localization and Text, Social Features and Communication

### messenger.proto.xmpp.errors.I18N_MESSENGER.server_error_user_room_creation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.I18N_MESSENGER"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.IChatError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getTitle", 
    "isModal"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.IChatError.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.IChatError"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.IChatError.isModal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.IChatError"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.IQHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.errors.IQHandler.getFilterString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.IQHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.errors.ProxyHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getFilterString"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyHandler"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.errors.ProxyHandler.getFilterString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.ProxyHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.xmpp.errors.ServerActionError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_action", 
    "getActionID", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.xmpp.errors.StanzaConditionError"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.ServerActionError.getActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.ServerActionError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.ServerActionError.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.ServerActionError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.ServerUserRoomCreationError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_error", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatError"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.ServerUserRoomCreationError.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.ServerUserRoomCreationError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.StanzaConditionError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_condition", 
    "getCondition", 
    "getErrorType", 
    "getMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatError"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.StanzaConditionError.getCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.StanzaConditionError"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.StanzaConditionError.getErrorType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.StanzaConditionError"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.StanzaConditionError.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.StanzaConditionError"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.StanzaErrorExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.StanzaErrorExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.StanzaErrorExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.StanzaErrorExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.StanzaErrorExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.WgErrorExtension

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDefaultData", 
    "parseTag"
  ], 
  "bases": [
    "messenger.proto.xmpp.extensions.PyExtension"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.WgErrorExtension.getDefaultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.WgErrorExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.WgErrorExtension.parseTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors.WgErrorExtension"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors._ChannelErrorID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getI18nKey", 
    "getName"
  ], 
  "bases": [
    "messenger.proto.shared_errors.I18nErrorID"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors._ChannelErrorID.getI18nKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors._ChannelErrorID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors._ChannelErrorID.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors._ChannelErrorID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors._ContactErrorID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getI18nKey", 
    "getName"
  ], 
  "bases": [
    "messenger.proto.shared_errors.I18nErrorID"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors._ContactErrorID.getI18nKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors._ContactErrorID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors._ContactErrorID.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors._ContactErrorID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors._LimitErrorID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getI18nKey", 
    "getName"
  ], 
  "bases": [
    "messenger.proto.shared_errors.I18nErrorID"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors._LimitErrorID.getI18nKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors._LimitErrorID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors._LimitErrorID.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors._LimitErrorID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors._UserRoomCreationErrorID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getI18nKey", 
    "getName"
  ], 
  "bases": [
    "messenger.proto.shared_errors.I18nErrorID"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors._UserRoomCreationErrorID.getI18nKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors._UserRoomCreationErrorID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors._UserRoomCreationErrorID.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.errors._UserRoomCreationErrorID"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.createChatBanError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (banInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.errors.createServerActionIQError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionID, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.createServerActionMessageError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionID, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.createServerActionPresenceError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (actionID, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.createServerIQError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.createServerMessageError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.createServerPresenceError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.errors.createServerUserRoomCreationIQError

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pyGlooxTag, roomName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

## Relationships

- messenger.proto.xmpp.errors._UserRoomCreationErrorID - **INHERITS** -> messenger.proto.shared_errors.I18nErrorID (Runtime class __bases__)
- messenger.proto.xmpp.errors._UserRoomCreationErrorID - **DECLARES_METHOD** -> messenger.proto.xmpp.errors._UserRoomCreationErrorID.getName (Runtime class dictionary)
- messenger.proto.xmpp.errors._UserRoomCreationErrorID - **DECLARES_METHOD** -> messenger.proto.xmpp.errors._UserRoomCreationErrorID.getI18nKey (Runtime class dictionary)
- messenger.proto.xmpp.errors.ClientIntLimitError - **INHERITS** -> messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.errors.ClientIntLimitError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.ClientIntLimitError.createError (Runtime class dictionary)
- messenger.proto.xmpp.errors.ClientContactError - **INHERITS** -> messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.errors.ClientContactError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.ClientContactError.createError (Runtime class dictionary)
- messenger.proto.xmpp.errors - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- messenger.proto.xmpp.errors.IChatError - **INHERITS** -> messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- messenger.proto.xmpp.errors.IChatError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.IChatError.isModal (Runtime class dictionary)
- messenger.proto.xmpp.errors.IChatError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.IChatError.getTitle (Runtime class dictionary)
- messenger.proto.xmpp.errors._ContactErrorID - **INHERITS** -> messenger.proto.shared_errors.I18nErrorID (Runtime class __bases__)
- messenger.proto.xmpp.errors._ContactErrorID - **DECLARES_METHOD** -> messenger.proto.xmpp.errors._ContactErrorID.getName (Runtime class dictionary)
- messenger.proto.xmpp.errors._ContactErrorID - **DECLARES_METHOD** -> messenger.proto.xmpp.errors._ContactErrorID.getI18nKey (Runtime class dictionary)
- messenger.proto.xmpp.errors - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- messenger.proto.xmpp.errors.StanzaErrorExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.errors.StanzaErrorExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.StanzaErrorExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.errors.StanzaErrorExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.StanzaErrorExtension.parseTag (Runtime class dictionary)
- messenger.proto.xmpp.errors.CLIENT_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.errors.StanzaConditionError - **INHERITS** -> messenger.proto.interfaces.IChatError (Runtime class __bases__)
- messenger.proto.xmpp.errors.StanzaConditionError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.StanzaConditionError.getErrorType (Runtime class dictionary)
- messenger.proto.xmpp.errors.StanzaConditionError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.StanzaConditionError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.errors.StanzaConditionError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.StanzaConditionError.getCondition (Runtime class dictionary)
- messenger.proto.xmpp.errors.ServerUserRoomCreationError - **INHERITS** -> messenger.proto.interfaces.IChatError (Runtime class __bases__)
- messenger.proto.xmpp.errors.ServerUserRoomCreationError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.ServerUserRoomCreationError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.errors - **IMPORTS** -> messenger.proto.xmpp.xmpp_constants (Runtime module namespace reference)
- messenger.proto.xmpp.errors.ClientChannelError - **INHERITS** -> messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.errors.ClientChannelError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.ClientChannelError.createError (Runtime class dictionary)
- messenger.proto.xmpp.errors.CLIENT_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.errors.ClientActionError - **INHERITS** -> messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.errors.ClientActionError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.ClientActionError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.errors.ClientActionError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.ClientActionError.createAction (Runtime class dictionary)
- messenger.proto.xmpp.errors.ClientActionError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.ClientActionError.getActionID (Runtime class dictionary)
- messenger.proto.xmpp.errors.ServerActionError - **INHERITS** -> messenger.proto.xmpp.errors.StanzaConditionError (Runtime class __bases__)
- messenger.proto.xmpp.errors.ServerActionError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.ServerActionError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.errors.ServerActionError - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.ServerActionError.getActionID (Runtime class dictionary)
- messenger.proto.xmpp.errors._LimitErrorID - **INHERITS** -> messenger.proto.shared_errors.I18nErrorID (Runtime class __bases__)
- messenger.proto.xmpp.errors._LimitErrorID - **DECLARES_METHOD** -> messenger.proto.xmpp.errors._LimitErrorID.getName (Runtime class dictionary)
- messenger.proto.xmpp.errors._LimitErrorID - **DECLARES_METHOD** -> messenger.proto.xmpp.errors._LimitErrorID.getI18nKey (Runtime class dictionary)
- messenger.proto.xmpp.errors.ProxyHandler - **INHERITS** -> messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.errors.ProxyHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.ProxyHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.errors._ChannelErrorID - **INHERITS** -> messenger.proto.shared_errors.I18nErrorID (Runtime class __bases__)
- messenger.proto.xmpp.errors._ChannelErrorID - **DECLARES_METHOD** -> messenger.proto.xmpp.errors._ChannelErrorID.getName (Runtime class dictionary)
- messenger.proto.xmpp.errors._ChannelErrorID - **DECLARES_METHOD** -> messenger.proto.xmpp.errors._ChannelErrorID.getI18nKey (Runtime class dictionary)
- messenger.proto.xmpp.errors.IQHandler - **INHERITS** -> messenger.proto.xmpp.extensions.PyHandler (Runtime class __bases__)
- messenger.proto.xmpp.errors.IQHandler - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.IQHandler.getFilterString (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.I18N_MESSENGER.client_action (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.I18N_MESSENGER.chat_action (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.I18N_MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.I18N_MESSENGER.chat_error (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.I18N_MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.I18N_MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.I18N_MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.I18N_MESSENGER.command_success (Runtime class dictionary)
- messenger.proto.xmpp.errors.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.I18N_MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.proto.xmpp.errors - **IMPORTS** -> messenger.proto.shared_errors (Runtime module namespace reference)
- messenger.proto.xmpp.errors.WgErrorExtension - **INHERITS** -> messenger.proto.xmpp.extensions.PyExtension (Runtime class __bases__)
- messenger.proto.xmpp.errors.WgErrorExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.WgErrorExtension.getDefaultData (Runtime class dictionary)
- messenger.proto.xmpp.errors.WgErrorExtension - **DECLARES_METHOD** -> messenger.proto.xmpp.errors.WgErrorExtension.parseTag (Runtime class dictionary)