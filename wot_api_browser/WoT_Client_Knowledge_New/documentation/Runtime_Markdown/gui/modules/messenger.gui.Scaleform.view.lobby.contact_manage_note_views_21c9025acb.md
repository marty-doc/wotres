# messenger.gui.Scaleform.view.lobby.contact_manage_note_views

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.view.lobby.contact_manage_note_views
- **Objects:** 79
- **Updated:** 2026-12-02 11:21:53

## Objects

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/view/lobby/contact_manage_note_views.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "CONTACT_LIMIT", 
    "ContactConverter", 
    "ContactCreateNoteView", 
    "ContactEditNoteView", 
    "ContactManageNoteView", 
    "ContactNoteManageViewMeta", 
    "MESSENGER", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "UsersStorage", 
    "absolute_import", 
    "g_settings", 
    "i18n", 
    "long", 
    "proto_getter", 
    "validateContactNote"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.CONTACT_LIMIT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BLOCK_MAX_COUNT", 
    "GROUPS_MAX_COUNT", 
    "GROUP_MAX_LENGTH", 
    "GROUP_MIN_LENGTH", 
    "NOTES_PER_PAGE", 
    "NOTE_MAX_CHARS_COUNT", 
    "NOTE_MIN_CHARS_COUNT", 
    "ROSTER_MAX_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter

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

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter._getColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter.getColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags, isOnline)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter.getGuiResourceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter.getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags, note)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter.makeBaseUserProps

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter.makeIconTag

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter.makeVO

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactCreateNoteView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getInitDataObject", 
    "_populate"
  ], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactCreateNoteView._getInitDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactCreateNoteView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactCreateNoteView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactCreateNoteView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getInitDataObject", 
    "_isTextValid", 
    "sendData"
  ], 
  "bases": [
    "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView._getInitDataObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView._isTextValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView.sendData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_extendInitData", 
    "_isTextValid", 
    "checkText", 
    "onOk", 
    "proto", 
    "sendData", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView._extendInitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, defData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView._isTextValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView.checkText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, txt)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView.onOk

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView.sendData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactNoteManageViewMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setUserPropsS", 
    "sendData"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactNoteManageViewMeta.as_setUserPropsS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactNoteManageViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactNoteManageViewMeta.sendData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactNoteManageViewMeta"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER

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

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.chat_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.chat_error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.client_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.client_error_channel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.client_error_contact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.client_error_limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.client_error_shared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.command_success

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.currencyUpdateSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operationName, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.listview_emptylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.personalMissionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.server_error_user_room_creation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MessengerStorageDescriptor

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

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MessengerStorageDescriptor"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.PROTO_TYPE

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

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage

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

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.long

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

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.long.bit_length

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
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.long"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.long"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.proto_getter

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

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.contact_manage_note_views.proto_getter"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.view.lobby.contact_manage_note_views.validateContactNote

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (note)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.long - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.long.conjugate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.long - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.long.bit_length (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactNoteManageViewMeta - **INHERITS** -> messenger.gui.Scaleform.meta.BaseManageContactViewMeta.BaseManageContactViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactNoteManageViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactNoteManageViewMeta.sendData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactNoteManageViewMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactNoteManageViewMeta.as_setUserPropsS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.reduce (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.all (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getUser (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.removeUser (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getCount (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.removeTags (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.setUser (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.addUser (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.clear (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.switch (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter.getColor (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter.getGuiResourceID (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter.makeIconTag (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter.getIcons (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter._getColors (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter.makeVO (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactConverter.makeBaseUserProps (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView - **INHERITS** -> messenger.gui.Scaleform.meta.ContactNoteManageViewMeta.ContactNoteManageViewMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView.sendData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView._extendInitData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView._isTextValid (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView.checkText (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView.onOk (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView - **INHERITS** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView._getInitDataObject (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView.sendData (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactEditNoteView._isTextValid (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactCreateNoteView - **INHERITS** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactManageNoteView (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactCreateNoteView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactCreateNoteView._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactCreateNoteView - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.ContactCreateNoteView._getInitDataObject (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.client_action (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.chat_action (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.chat_error (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.command_success (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.proto_getter - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.contact_manage_note_views.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.contact_manage_note_views.CONTACT_LIMIT - **INHERITS** -> __builtin__.object (Runtime class __bases__)