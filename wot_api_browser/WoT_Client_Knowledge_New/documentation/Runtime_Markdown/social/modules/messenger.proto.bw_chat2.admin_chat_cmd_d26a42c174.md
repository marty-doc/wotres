# messenger.proto.bw_chat2.admin_chat_cmd

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Social Features and Communication
- **Identifier:** REPL://module/messenger.proto.bw_chat2.admin_chat_cmd
- **Objects:** 135
- **Updated:** 2026-12-02 11:21:56

## Objects

### messenger.proto.bw_chat2.admin_chat_cmd

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/admin_chat_cmd.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "I18N_MESSENGER", 
    "LOG_WARNING", 
    "MESSENGER_COMMAND_TYPE", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "PlayerCtxStorage", 
    "ReprInjector", 
    "SoftException", 
    "_ACTIONS", 
    "_AVAILABLE_PARSERS", 
    "_AdminChatCommandDecorator", 
    "_AdminCommandI18nError", 
    "_ArgsParser", 
    "_COMMANDS_BY_NAMES", 
    "_ChatCommand", 
    "_ERRORS", 
    "_MAX_BAN_TIME", 
    "_ParsingError", 
    "_ParsingResult", 
    "_SimpleAdminCommandError", 
    "_TIME_LETTER_TO_MULTIPLIER", 
    "_UserBanArgsParser", 
    "_UserBanUnBanArgsParser", 
    "_UserUnBanArgsParser", 
    "absolute_import", 
    "basestring", 
    "getCommandFromLine", 
    "i18n", 
    "isAccountNameValid", 
    "long", 
    "makeDecorator", 
    "messageArgs", 
    "normalizedAccountName", 
    "parseCommandLine", 
    "unicode"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER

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

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.chat_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.chat_error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_channel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_contact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER"
}

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_shared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.command_success

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.currencyUpdateSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operationName, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.listview_emptylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER"
}

**Additional Topics:** Equipment and Consumables, User Interface

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.personalMissionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.server_error_user_room_creation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### messenger.proto.bw_chat2.admin_chat_cmd.MESSENGER_COMMAND_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ADMIN", 
    "BATTLE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.MessengerStorageDescriptor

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

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### messenger.proto.bw_chat2.admin_chat_cmd.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.MessengerStorageDescriptor"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model, XML and Game Configuration

### messenger.proto.bw_chat2.admin_chat_cmd.PROTO_TYPE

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

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_PlayerCtxStorage__accAttrs", 
    "_PlayerCtxStorage__banInfo", 
    "_PlayerCtxStorage__cachedItems", 
    "_PlayerCtxStorage__clanInfo", 
    "_PlayerCtxStorage__denunciations", 
    "_PlayerCtxStorage__eManager", 
    "_getCachedData", 
    "_setCachedData", 
    "addDenunciationFor", 
    "clear", 
    "getBanInfo", 
    "getCachedItem", 
    "getClanAbbrev", 
    "getClanDbID", 
    "getClanInfo", 
    "getClanRole", 
    "hasAnyDenunciationSubmitted", 
    "hasDenunciationFor", 
    "isBanned", 
    "isChatAdmin", 
    "isGameAdmin", 
    "onAccountAttrsChanged", 
    "onClanInfoChanged", 
    "onDenunciationsChanged", 
    "setAccountAttrs", 
    "setBanInfo", 
    "setCachedItem", 
    "setClanInfo"
  ], 
  "bases": [
    "messenger.storage.local_cache.SimpleCachedStorage"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.addDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.hasAnyDenunciationSubmitted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.hasDenunciationFor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, violatorID, topicID, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.isBanned

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.isChatAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.isGameAdmin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setAccountAttrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accAttrs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setBanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, banInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setCachedItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "simple", 
    "withParent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector.simple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector.withParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *argNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BROADCAST_BATTLE_MESSAGE", 
    "BROADCAST_UNIT_MESSAGE", 
    "CUSTOM_ACTION_ID", 
    "DEINIT_BATTLE_CHAT", 
    "DEINIT_UNIT_CHAT", 
    "ENTER_VOIP_CHANNEL", 
    "FIND_USERS_BY_NAME", 
    "GET_VOIP_CREDENTIALS", 
    "INIT_BATTLE_CHAT", 
    "INIT_UNIT_CHAT", 
    "LEAVE_VOIP_CHANNEL", 
    "LOG_VIVOX_LOGIN", 
    "ON_BATTLE_MESSAGE_BROADCAST", 
    "ON_UNIT_MESSAGE_BROADCAST", 
    "REINIT_BATTLE_CHAT", 
    "RESPONSE_FAILURE", 
    "RESPONSE_SUCCESS", 
    "_ADMIN_COMMAND_START_ID", 
    "_BATTLE_ACTION_END_ID", 
    "_BATTLE_ACTION_START_ID", 
    "_BATTLE_CHAT_COMMAND_START_ID", 
    "_UNIT_ACTION_END_ID", 
    "_UNIT_ACTION_START_ID", 
    "_UNIT_COMMAND_START_ID", 
    "adminChatCommandFromActionID", 
    "battleChatCommandFromActionID", 
    "getActionName", 
    "isBattleChatAction", 
    "isChatActionSusceptibleToBan", 
    "isRateLimitedBroadcastFromClient", 
    "isUnitChatAction", 
    "unitChatCommandFromActionID"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_actionID", 
    "getCommandText", 
    "getCommandType", 
    "getID", 
    "getProtoType"
  ], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getCommandText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Python API and Object Model

### messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getCommandType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getProtoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator"
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.admin_chat_cmd._AdminCommandI18nError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw_chat2.errors._AdminCommandError"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "parse_args", 
    "playerCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser.parse_args

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argsLine)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_clientID", 
    "_protoData", 
    "getClientID", 
    "getCommandText", 
    "getCommandType", 
    "getProtoData", 
    "setClientID"
  ], 
  "bases": [
    "messenger.proto.entities.ChatEntity"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getCommandText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getCommandType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getProtoData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.setClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ERRORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CANNOT_BAN_ONESELF", 
    "COMMAND_IN_TEAM_COOLDOWN", 
    "CUSTOM_ERROR_ID", 
    "GENERIC_ERROR", 
    "IN_CHAT_BAN", 
    "IN_COOLDOWN", 
    "IS_BUSY", 
    "NOT_ALLOWED", 
    "NOT_READY", 
    "NO_ERROR", 
    "USER_NOT_FOUND", 
    "WRONG_ARGS", 
    "getErrorName"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ERRORS.getErrorName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ERRORS"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._MAX_BAN_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5256000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getError", 
    "hasError", 
    "i18nKey"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingError.getError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ParsingError"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingError.hasError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ParsingError"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_next", 
    "args", 
    "getError", 
    "hasError", 
    "id", 
    "tail"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult._next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult.getError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult.hasError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._SimpleAdminCommandError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw_chat2.errors._AdminCommandError"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._UserBanArgsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "parse_args"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._UserBanArgsParser.parse_args

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argsLine)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._UserBanArgsParser"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "parse_args"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser.parse_args

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argsLine)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd._UserUnBanArgsParser

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.basestring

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.getCommandFromLine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.isAccountNameValid

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.long"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.long"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.makeDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (result, clientID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.admin_chat_cmd.messageArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.normalizedAccountName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.parseCommandLine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.unicode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> string or unicode

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> string or unicode

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.endswith(suffix[, start[, end]]) -> bool

Return True if S ends with the specified suffix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.find(sub [,start [,end]]) -> int

Return the lowest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. upper- and titlecase characters may only
follow uncased characters and lowercase characters only cased ones.
Return False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rfind(sub [,start [,end]]) -> int

Return the highest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string, starting at the end of the string and
working to the front.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are
removed from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.startswith(prefix[, start[, end]]) -> bool

Return True if S starts with the specified prefix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table) -> unicode

Return a copy of the string S, where all characters have been mapped
through the given translation table, which must be a mapping of
Unicode ordinals to Unicode ordinals, Unicode strings or None.
Unmapped characters are left untouched. Characters mapped to None
are deleted.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Localization and Text, Equipment and Consumables

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.admin_chat_cmd.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.admin_chat_cmd.unicode"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

## Relationships

- messenger.proto.bw_chat2.admin_chat_cmd - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- messenger.proto.bw_chat2.admin_chat_cmd._UserUnBanArgsParser - **INHERITS** -> messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **INHERITS** -> messenger.storage.local_cache.SimpleCachedStorage (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getBanInfo (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.isGameAdmin (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanDbID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.hasAnyDenunciationSubmitted (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanAbbrev (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.hasDenunciationFor (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanRole (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setAccountAttrs (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setBanInfo (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage._getCachedData (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getCachedItem (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.addDenunciationFor (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage._setCachedData (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setClanInfo (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.isChatAdmin (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.setCachedItem (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.getClanInfo (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.PlayerCtxStorage.isBanned (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand - **INHERITS** -> messenger.proto.entities.ChatEntity (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getCommandText (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.setClientID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getCommandType (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getClientID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ChatCommand.getProtoData (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector.simple (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.ReprInjector.withParent (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._AdminCommandI18nError - **INHERITS** -> messenger.proto.bw_chat2.errors._AdminCommandError (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._SimpleAdminCommandError - **INHERITS** -> messenger.proto.bw_chat2.errors._AdminCommandError (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.upper (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.isnumeric (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.startswith (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.lstrip (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.rpartition (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.replace (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.isdigit (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.endswith (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.splitlines (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.expandtabs (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.strip (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.ljust (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.isdecimal (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.rjust (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.isalnum (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.rindex (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.capitalize (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.format (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.find (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.decode (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.isalpha (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.split (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.rstrip (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode._formatter_parser (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.translate (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.istitle (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.index (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.swapcase (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.islower (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.zfill (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.rsplit (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.encode (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.count (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.lower (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.join (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.center (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.partition (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.rfind (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.isspace (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode._formatter_field_name_split (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.title (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.unicode.isupper (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.getActionName (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ACTIONS.isBattleChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ERRORS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ERRORS.getErrorName (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingError - **INHERITS** -> messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingError - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ParsingError.getError (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingError - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ParsingError.hasError (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.MESSENGER_COMMAND_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._UserBanArgsParser - **INHERITS** -> messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._UserBanArgsParser - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._UserBanArgsParser.parse_args (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.long - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.long.conjugate (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.long - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.long.bit_length (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator - **INHERITS** -> messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getCommandType (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getCommandText (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._AdminChatCommandDecorator.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_action (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.chat_action (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.chat_error (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.command_success (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd.I18N_MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser.parse_args (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult._next (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult.getError (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._ParsingResult.hasError (Runtime class dictionary)
- messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser - **INHERITS** -> messenger.proto.bw_chat2.admin_chat_cmd._ArgsParser (Runtime class __bases__)
- messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser - **DECLARES_METHOD** -> messenger.proto.bw_chat2.admin_chat_cmd._UserBanUnBanArgsParser.parse_args (Runtime class dictionary)