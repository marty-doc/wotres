# messenger.proto.migration.contacts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Social Features and Communication
- **Identifier:** REPL://module/messenger.proto.migration.contacts
- **Objects:** 92
- **Updated:** 2026-12-02 11:21:58

## Objects

### messenger.proto.migration.contacts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/migration/contacts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BWContactsManagerProxy", 
    "CLIENT_ACTION_ID", 
    "CLIENT_ERROR_ID", 
    "ClientActionError", 
    "ContactsManagerProxy", 
    "CoolDownEvent", 
    "MESSENGER_ACTION_IDS", 
    "MigrationProxy", 
    "REQUEST_SCOPE", 
    "XMPPContactsManagerProxy", 
    "_showClientActionError", 
    "absolute_import", 
    "coolDownEventParams", 
    "g_messengerEvents"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.BWContactsManagerProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "addFriend", 
    "addGroup", 
    "addIgnored", 
    "approveFriendship", 
    "cancelFriendship", 
    "createPrivateChannel", 
    "getUserSearchCooldownInfo", 
    "getUserSearchProcessor", 
    "moveFriendToGroup", 
    "removeFriend", 
    "removeGroup", 
    "removeIgnored", 
    "removeNote", 
    "renameGroup", 
    "requestFriendship", 
    "setMuted", 
    "setNote", 
    "unsetMuted"
  ], 
  "bases": [
    "messenger.proto.migration.contacts.ContactsManagerProxy"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.BWContactsManagerProxy.addFriend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.addGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.BWContactsManagerProxy.addIgnored

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.BWContactsManagerProxy.approveFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.cancelFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.createPrivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.BWContactsManagerProxy.getUserSearchCooldownInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.BWContactsManagerProxy.getUserSearchProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### messenger.proto.migration.contacts.BWContactsManagerProxy.moveFriendToGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.removeFriend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.removeGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.BWContactsManagerProxy.removeIgnored

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.BWContactsManagerProxy.removeNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.BWContactsManagerProxy.renameGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldName, newName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.BWContactsManagerProxy.requestFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

### messenger.proto.migration.contacts.BWContactsManagerProxy.setMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.BWContactsManagerProxy.setNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, note)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.BWContactsManagerProxy.unsetMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.BWContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.CLIENT_ACTION_ID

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.migration.contacts.CLIENT_ERROR_ID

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.migration.contacts.ClientActionError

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.migration.contacts.ClientActionError.createAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ClientActionError"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.migration.contacts.ClientActionError.getActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ClientActionError"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.migration.contacts.ClientActionError.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ClientActionError"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addFriend", 
    "addGroup", 
    "addIgnored", 
    "approveFriendship", 
    "cancelFriendship", 
    "createPrivateChannel", 
    "getUserSearchCooldownInfo", 
    "getUserSearchProcessor", 
    "isBidiFriendshipSupported", 
    "isGroupSupported", 
    "isNoteSupported", 
    "moveFriendToGroup", 
    "removeFriend", 
    "removeGroup", 
    "removeIgnored", 
    "removeNote", 
    "renameGroup", 
    "requestFriendship", 
    "setMuted", 
    "setNote", 
    "unsetMuted"
  ], 
  "bases": [
    "messenger.proto.migration.proxy.MigrationProxy"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.addFriend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.addGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.addIgnored

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.approveFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.cancelFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.createPrivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.getUserSearchCooldownInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.getUserSearchProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### messenger.proto.migration.contacts.ContactsManagerProxy.isBidiFriendshipSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.isGroupSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.isNoteSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.moveFriendToGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.removeFriend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.removeGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.removeIgnored

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.removeNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.renameGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldName, newName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.requestFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

### messenger.proto.migration.contacts.ContactsManagerProxy.setMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.setNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, note)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.ContactsManagerProxy.unsetMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.ContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.CoolDownEvent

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

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS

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

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.MESSENGER_ACTION_IDS"
}

### messenger.proto.migration.contacts.MigrationProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_proto", 
    "clear"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.MigrationProxy.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.MigrationProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.REQUEST_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BATTLE_ACTION", 
    "BATTLE_CONTROL", 
    "BW_CHAT2", 
    "FORTIFICATION", 
    "GLOBAL", 
    "PRB_CONTROL", 
    "STRONGHOLD", 
    "WGCG", 
    "WGNP", 
    "XMPP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.migration.contacts.XMPPContactsManagerProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_notifyError", 
    "addFriend", 
    "addGroup", 
    "addIgnored", 
    "approveFriendship", 
    "cancelFriendship", 
    "createPrivateChannel", 
    "getUserSearchCooldownInfo", 
    "getUserSearchProcessor", 
    "isBidiFriendshipSupported", 
    "isGroupSupported", 
    "isNoteSupported", 
    "moveFriendToGroup", 
    "removeFriend", 
    "removeGroup", 
    "removeIgnored", 
    "removeNote", 
    "renameGroup", 
    "requestFriendship", 
    "setMuted", 
    "setNote", 
    "unsetMuted"
  ], 
  "bases": [
    "messenger.proto.migration.contacts.ContactsManagerProxy"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy._notifyError

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.addFriend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.addGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.addIgnored

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.approveFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.cancelFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.createPrivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.getUserSearchCooldownInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.getUserSearchProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.isBidiFriendshipSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.isGroupSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.isNoteSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.moveFriendToGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeFriend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeIgnored

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.renameGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, oldName, newName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.requestFriendship

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.setMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.setNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID, note)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts.XMPPContactsManagerProxy.unsetMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.XMPPContactsManagerProxy"
}

**Additional Topics:** Equipment and Consumables

### messenger.proto.migration.contacts._showClientActionError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger.proto.migration.contacts.coolDownEventParams

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

coolDownEventParams(eventType, requestScope, actionId)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "actionId", 
    "eventType", 
    "requestScope"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

### messenger.proto.migration.contacts.coolDownEventParams._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.coolDownEventParams"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.migration.contacts.coolDownEventParams._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new coolDownEventParams object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.coolDownEventParams"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.migration.contacts.coolDownEventParams._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new coolDownEventParams object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.migration.contacts.coolDownEventParams"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.migration.contacts.coolDownEventParams.actionId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.contacts.coolDownEventParams"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.migration.contacts.coolDownEventParams.eventType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.contacts.coolDownEventParams"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### messenger.proto.migration.contacts.coolDownEventParams.requestScope

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.migration.contacts.coolDownEventParams"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Missions and Objectives

## Relationships

- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **INHERITS** -> messenger.proto.migration.contacts.ContactsManagerProxy (Runtime class __bases__)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.requestFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.setMuted (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.addIgnored (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeFriend (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.getUserSearchProcessor (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.approveFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.setNote (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.cancelFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeNote (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.moveFriendToGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.removeIgnored (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.addFriend (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.isBidiFriendshipSupported (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.isGroupSupported (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.unsetMuted (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.getUserSearchCooldownInfo (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.isNoteSupported (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.addGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy._notifyError (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.renameGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.XMPPContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.XMPPContactsManagerProxy.createPrivateChannel (Runtime class dictionary)
- messenger.proto.migration.contacts.MigrationProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.contacts.MigrationProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.MigrationProxy.clear (Runtime class dictionary)
- messenger.proto.migration.contacts.CoolDownEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- messenger.proto.migration.contacts.CLIENT_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.contacts.REQUEST_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.contacts.ClientActionError - **INHERITS** -> messenger.proto.shared_errors.ClientError (Runtime class __bases__)
- messenger.proto.migration.contacts.ClientActionError - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ClientActionError.getMessage (Runtime class dictionary)
- messenger.proto.migration.contacts.ClientActionError - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ClientActionError.createAction (Runtime class dictionary)
- messenger.proto.migration.contacts.ClientActionError - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ClientActionError.getActionID (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **INHERITS** -> messenger.proto.migration.proxy.MigrationProxy (Runtime class __bases__)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.requestFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.setMuted (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.addIgnored (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.removeFriend (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.getUserSearchProcessor (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.approveFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.setNote (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.cancelFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.removeNote (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.moveFriendToGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.removeGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.removeIgnored (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.addFriend (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.isBidiFriendshipSupported (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.isGroupSupported (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.unsetMuted (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.getUserSearchCooldownInfo (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.isNoteSupported (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.addGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.renameGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.ContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.ContactsManagerProxy.createPrivateChannel (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **INHERITS** -> messenger.proto.migration.contacts.ContactsManagerProxy (Runtime class __bases__)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.requestFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.setMuted (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.addIgnored (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.removeFriend (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.getUserSearchProcessor (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.approveFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.setNote (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.cancelFriendship (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.removeNote (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.moveFriendToGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.removeGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.removeIgnored (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.addFriend (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.unsetMuted (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.getUserSearchCooldownInfo (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.addGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.renameGroup (Runtime class dictionary)
- messenger.proto.migration.contacts.BWContactsManagerProxy - **DECLARES_METHOD** -> messenger.proto.migration.contacts.BWContactsManagerProxy.createPrivateChannel (Runtime class dictionary)
- messenger.proto.migration.contacts.CLIENT_ERROR_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.migration.contacts.coolDownEventParams - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.migration.contacts.coolDownEventParams - **DECLARES_METHOD** -> messenger.proto.migration.contacts.coolDownEventParams._make (Runtime class dictionary)
- messenger.proto.migration.contacts.coolDownEventParams - **DECLARES_PROPERTY** -> messenger.proto.migration.contacts.coolDownEventParams.eventType (Runtime property descriptor)
- messenger.proto.migration.contacts.coolDownEventParams - **DECLARES_METHOD** -> messenger.proto.migration.contacts.coolDownEventParams._replace (Runtime class dictionary)
- messenger.proto.migration.contacts.coolDownEventParams - **DECLARES_METHOD** -> messenger.proto.migration.contacts.coolDownEventParams._asdict (Runtime class dictionary)
- messenger.proto.migration.contacts.coolDownEventParams - **DECLARES_PROPERTY** -> messenger.proto.migration.contacts.coolDownEventParams.requestScope (Runtime property descriptor)
- messenger.proto.migration.contacts.coolDownEventParams - **DECLARES_PROPERTY** -> messenger.proto.migration.contacts.coolDownEventParams.actionId (Runtime property descriptor)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.getActionName (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.migration.contacts.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger.proto.migration.contacts.MESSENGER_ACTION_IDS.isBattleChatAction (Runtime class dictionary)