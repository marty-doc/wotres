# messenger.proto.xmpp.messages.muc

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.messages.muc
- **Objects:** 115
- **Updated:** 2026-12-02 11:22:02

## Objects

### messenger.proto.xmpp.messages.muc

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/messages/muc.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ACTION_RESULT", 
    "CHANNEL_ERROR_ID", 
    "CLIENT_ACTION_ID", 
    "CLIENT_ERROR_ID", 
    "ChatProvider", 
    "ClanJoinAction", 
    "ClientActionError", 
    "ClientChannelError", 
    "ClientHolder", 
    "CreateAction", 
    "ENTRY_STEP", 
    "ERROR_TYPE", 
    "IQ_TYPE", 
    "JoinAction", 
    "LazyJoinAction", 
    "LazyLeaveAction", 
    "LeaveAction", 
    "MESSAGE_TYPE", 
    "MUCProvider", 
    "MUC_STATUS", 
    "PRESENCE", 
    "_LOG", 
    "_RoomAction", 
    "absolute_import", 
    "chat_ext", 
    "disco", 
    "entities", 
    "errors", 
    "g_logOutput", 
    "g_messengerEvents", 
    "g_settings", 
    "jid_entity", 
    "listitems", 
    "utils", 
    "viewvalues"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ACTION_RESULT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ADD_TO_STORAGE", 
    "DO_NOTHING", 
    "LAZY_JOIN", 
    "LAZY_LEAVE", 
    "REMOVE_FROM_STORAGE", 
    "SHOW_ROOM"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.CHANNEL_ERROR_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "NAME_ALREADY_EXISTS", 
    "NAME_EMPTY", 
    "NAME_INVALID", 
    "PASSWORDS_NOT_EQUALS", 
    "PASSWORD_EMPTY", 
    "PASSWORD_INVALID", 
    "RETYPE_EMPTY", 
    "RETYPE_INVALID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.CLIENT_ACTION_ID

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

### messenger.proto.xmpp.messages.muc.CLIENT_ERROR_ID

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

### messenger.proto.xmpp.messages.muc.ChatProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_addChannel", 
    "_getChannelsIterator", 
    "_removeChannel", 
    "_repeatMessage", 
    "_searchChannel", 
    "addMessage", 
    "channelsStorage", 
    "clear", 
    "getChannelByJID", 
    "getChannelByName", 
    "handleIQ", 
    "handlePresence", 
    "hasChannel", 
    "playerCtx", 
    "release", 
    "restore", 
    "sendMessage", 
    "setUserAction", 
    "suspend", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider._addChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider._getChannelsIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider._removeChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider._repeatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, body, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider._searchChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider.addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider.getChannelByJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider.getChannelByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider.handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider.handlePresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider.hasChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### messenger.proto.xmpp.messages.muc.ChatProvider.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, body, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider.setUserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, contact)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ChatProvider.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClanJoinAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getActionID", 
    "_join", 
    "_leave", 
    "_remove"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.muc.JoinAction"
  ]
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClanJoinAction._getActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClanJoinAction"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClanJoinAction._join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClanJoinAction"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClanJoinAction._leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClanJoinAction"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClanJoinAction._remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClanJoinAction"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClientActionError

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

### messenger.proto.xmpp.messages.muc.ClientActionError.createAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientActionError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClientActionError.getActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientActionError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClientActionError.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientActionError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClientChannelError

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

### messenger.proto.xmpp.messages.muc.ClientChannelError.createError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, errorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientChannelError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClientHolder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_clearClient", 
    "_client", 
    "_setClient", 
    "client"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClientHolder._clearClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClientHolder._client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClientHolder._setClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.muc.ClientHolder.client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.ClientHolder"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.xmpp.messages.muc.CreateAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_doStart", 
    "_getActionID", 
    "_join", 
    "_leave", 
    "_setIQError", 
    "_setIQResult"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.muc._RoomAction"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.CreateAction._doStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.CreateAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.CreateAction._getActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.CreateAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.CreateAction._join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.CreateAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.CreateAction._leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.CreateAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.CreateAction._setIQError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.CreateAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.CreateAction._setIQResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.CreateAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ENTRY_STEP

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "GET_DISCO_INFO", 
    "PASSWORD_REQUIRED", 
    "SEND_PRESENCE", 
    "SET_DATA_FORM", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.int"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.ERROR_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "AUTH", 
    "CANCEL", 
    "MODIFY", 
    "WAIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.IQ_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ERROR", 
    "GET", 
    "INVALID", 
    "RESULT", 
    "SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.JoinAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_doStart", 
    "_getActionID", 
    "_join", 
    "_leave", 
    "_setIQResult"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.muc._RoomAction"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.JoinAction._doStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.JoinAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.JoinAction._getActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.JoinAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.JoinAction._join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.JoinAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.JoinAction._leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.JoinAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.JoinAction._setIQResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.JoinAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.LazyJoinAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_doStart", 
    "_join"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.muc.JoinAction"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.LazyJoinAction._doStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.LazyJoinAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.LazyJoinAction._join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.LazyJoinAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.LazyLeaveAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_leave"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.muc.LeaveAction"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.LazyLeaveAction._leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.LazyLeaveAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.LeaveAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_doStart", 
    "_getActionID", 
    "_join", 
    "_leave"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.muc._RoomAction"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.LeaveAction._doStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.LeaveAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.LeaveAction._getActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.LeaveAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.LeaveAction._join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.LeaveAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.LeaveAction._leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.LeaveAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MESSAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CHAT", 
    "ERROR", 
    "GROUPCHAT", 
    "HEADLINE", 
    "INVALID", 
    "NORMAL", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_MUCProvider__actions", 
    "_MUCProvider__addMember", 
    "_MUCProvider__filterActions", 
    "_MUCProvider__isAccountInited", 
    "_MUCProvider__removeMember", 
    "_searchChannel", 
    "addMessage", 
    "clear", 
    "createJoinAction", 
    "createLeaveAction", 
    "createRoom", 
    "handleIQ", 
    "handlePresence", 
    "handlePresenceError", 
    "joinToRoom", 
    "leaveFromRoom", 
    "release", 
    "restore", 
    "suspend"
  ], 
  "bases": [
    "messenger.proto.xmpp.messages.provider.ChatProvider"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider._MUCProvider__addMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, dbID, nickname, presence, mucInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider._MUCProvider__filterActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider._MUCProvider__removeMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, dbID, nickname)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider._searchChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider.addMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider.createJoinAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider.createLeaveAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider.createRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider.handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider.handlePresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider.handlePresenceError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider.joinToRoom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider.leaveFromRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roomJID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider.release

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUCProvider.restore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication, Store and Purchases

### messenger.proto.xmpp.messages.muc.MUCProvider.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc.MUCProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.MUC_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CREATE_ROOM", 
    "INCLUDE_PRESENCE_STANZA", 
    "SELF_PRESENCE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.PRESENCE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "AVAILABLE", 
    "AWAY", 
    "CHAT", 
    "DND", 
    "OFFLINE", 
    "RANGE", 
    "UNAVAILABLE", 
    "UNKNOWN", 
    "XA"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._LOG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BLOCK_LIST", 
    "CONNECTION", 
    "GENERIC", 
    "GLOOX_SOURCE", 
    "GLOOX_XML", 
    "GROUP", 
    "LOGIN", 
    "MESSAGE", 
    "OBSOLETE", 
    "PY_WRAPPER", 
    "RESOURCE", 
    "ROSTER", 
    "SETTINGS", 
    "SUBSCRIPTION", 
    "SYNC", 
    "TOKEN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_doStart", 
    "_getActionID", 
    "_getUserJID", 
    "_iqID", 
    "_join", 
    "_leave", 
    "_name", 
    "_remove", 
    "_result", 
    "_room", 
    "_sendIQ", 
    "_sendPresence", 
    "_setIQError", 
    "_setIQResult", 
    "_setPresenceError", 
    "_step", 
    "clear", 
    "getResult", 
    "getRoom", 
    "getRoomJID", 
    "getRoomName", 
    "getStep", 
    "isRunning", 
    "isUserAction", 
    "setIQ", 
    "setPassword", 
    "setPresence", 
    "setPresenceError", 
    "start"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction._doStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction._getActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction._getUserJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction._join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction._leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction._remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction._sendIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, query)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction._sendPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presence)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction._setIQError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction._setIQResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction._setPresenceError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.getResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.getRoom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.getRoomJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.getRoomName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.getStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.isUserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.setIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, tag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.setPassword

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, password)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.setPresence

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, dbID, nickname, presence, mucInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.setPresenceError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc._RoomAction.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.messages.muc._RoomAction"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.g_logOutput

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.messages.muc.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.proto.xmpp.messages.muc.CreateAction - **INHERITS** -> messenger.proto.xmpp.messages.muc._RoomAction (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.CreateAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.CreateAction._setIQResult (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.CreateAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.CreateAction._doStart (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.CreateAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.CreateAction._getActionID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.CreateAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.CreateAction._join (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.CreateAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.CreateAction._setIQError (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.CreateAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.CreateAction._leave (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider.hasChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider._repeatMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider.getChannelByName (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider.getChannelByJID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider.setUserAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider.handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider._getChannelsIterator (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider._removeChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider.sendMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ChatProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ChatProvider._addChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LazyJoinAction - **INHERITS** -> messenger.proto.xmpp.messages.muc.JoinAction (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.LazyJoinAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.LazyJoinAction._doStart (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LazyJoinAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.LazyJoinAction._join (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.PRESENCE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ClientChannelError - **INHERITS** -> messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ClientChannelError - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ClientChannelError.createError (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ERROR_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.MUCProvider - **INHERITS** -> messenger.proto.xmpp.messages.provider.ChatProvider (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.restore (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.suspend (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider._searchChannel (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.leaveFromRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.handlePresenceError (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider._MUCProvider__addMember (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.createRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.createJoinAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider._MUCProvider__filterActions (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.addMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.handlePresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.joinToRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider._MUCProvider__removeMember (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.createLeaveAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUCProvider - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.MUCProvider.release (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ENTRY_STEP - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.IQ_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.LazyLeaveAction - **INHERITS** -> messenger.proto.xmpp.messages.muc.LeaveAction (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.LazyLeaveAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.LazyLeaveAction._leave (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc - **EXPOSES_RUNTIME_INSTANCE** -> messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.messages.muc - **IMPORTS** -> messenger.proto.xmpp.extensions.chat (Runtime module namespace reference)
- messenger.proto.xmpp.messages.muc.MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.CLIENT_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ACTION_RESULT - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc - **IMPORTS** -> messenger.proto.xmpp.errors (Runtime module namespace reference)
- messenger.proto.xmpp.messages.muc.CHANNEL_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.CLIENT_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ClientHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LeaveAction - **INHERITS** -> messenger.proto.xmpp.messages.muc._RoomAction (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.LeaveAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.LeaveAction._leave (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LeaveAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.LeaveAction._doStart (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LeaveAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.LeaveAction._getActionID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.LeaveAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.LeaveAction._join (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientActionError - **INHERITS** -> messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ClientActionError - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ClientActionError.getMessage (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientActionError - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ClientActionError.createAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClientActionError - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ClientActionError.getActionID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.MUC_STATUS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc - **IMPORTS** -> messenger.proto.xmpp.extensions.disco (Runtime module namespace reference)
- messenger.proto.xmpp.messages.muc - **IMPORTS** -> messenger.proto.xmpp.entities (Runtime module namespace reference)
- messenger.proto.xmpp.messages.muc.ClanJoinAction - **INHERITS** -> messenger.proto.xmpp.messages.muc.JoinAction (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.ClanJoinAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ClanJoinAction._remove (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClanJoinAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ClanJoinAction._join (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClanJoinAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ClanJoinAction._getActionID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.ClanJoinAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.ClanJoinAction._leave (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc - **IMPORTS** -> messenger.proto.xmpp.jid (Runtime module namespace reference)
- messenger.proto.xmpp.messages.muc._LOG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.JoinAction - **INHERITS** -> messenger.proto.xmpp.messages.muc._RoomAction (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc.JoinAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.JoinAction._setIQResult (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.JoinAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.JoinAction._join (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.JoinAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.JoinAction._doStart (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.JoinAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.JoinAction._getActionID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc.JoinAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc.JoinAction._leave (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction._setIQResult (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.setPresenceError (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.getResult (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction._doStart (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction._join (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction._sendPresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction._setIQError (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction._setPresenceError (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.isRunning (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.setIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction._sendIQ (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.setPresence (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.clear (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction._getActionID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.getStep (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction._getUserJID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.isUserAction (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction._remove (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.start (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.getRoomJID (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction._leave (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.getRoomName (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.setPassword (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc._RoomAction - **DECLARES_METHOD** -> messenger.proto.xmpp.messages.muc._RoomAction.getRoom (Runtime class dictionary)
- messenger.proto.xmpp.messages.muc - **IMPORTS** -> gui.shared.utils (Runtime module namespace reference)