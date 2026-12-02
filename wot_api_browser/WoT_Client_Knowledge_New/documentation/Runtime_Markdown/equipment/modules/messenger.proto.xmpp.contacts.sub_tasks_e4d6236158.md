# messenger.proto.xmpp.contacts.sub_tasks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.contacts.sub_tasks
- **Objects:** 26
- **Updated:** 2026-12-02 11:21:59

## Objects

### messenger.proto.xmpp.contacts.sub_tasks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/contacts/sub_tasks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ApproveSubscriptionTask", 
    "AskSubscriptionTask", 
    "CLIENT_ACTION_ID", 
    "CancelSubscriptionTask", 
    "SyncSubscriptionTask", 
    "TaskResult", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "_ChangeSubscriptionTask", 
    "_SUB", 
    "absolute_import", 
    "errors"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_doRun", 
    "_getError", 
    "_tasks", 
    "clone", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask._doRun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask._getError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask.clone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask.sync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_doRun", 
    "_getError", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask._doRun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask._getError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask.sync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.sub_tasks.CLIENT_ACTION_ID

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

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRun", 
    "isInstantaneous"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask._doRun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_doRun", 
    "_doSync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask"
  ]
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask._doRun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask._doSync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.sub_tasks.TaskResult

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CLEAR", 
    "CLONE", 
    "CREATE_SEQ", 
    "REMOVE", 
    "RUNNING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.USER_ACTION_ID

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

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.USER_TAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BAN_CHAT", 
    "CACHED", 
    "CLAN_MEMBER", 
    "CURRENT", 
    "FRIEND", 
    "IGNORED", 
    "IGNORED_TMP", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "INVALID_NAME", 
    "INVALID_RATING", 
    "MUTED", 
    "OTHER_CLAN_MEMBER", 
    "PRESENCE_DND", 
    "SEARCH", 
    "SUB_APPROVED", 
    "SUB_CANCELED", 
    "SUB_FROM", 
    "SUB_IN_PROCESS", 
    "SUB_NONE", 
    "SUB_PENDING_IN", 
    "SUB_PENDING_OUT", 
    "SUB_TO", 
    "TEMP", 
    "WO_NOTIFICATION", 
    "_ALL_CONTACTS", 
    "_CLOSED_CONTACTS", 
    "_SHARED_TAGS", 
    "filterAllContactsTags", 
    "filterClosedContactsTags", 
    "filterSharedTags", 
    "filterToRemoveTags"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.sub_tasks.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_auto"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.sub_tasks._SUB

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "OFF", 
    "ON", 
    "PENDING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask - **INHERITS** -> messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask.clone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.ApproveSubscriptionTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks - **IMPORTS** -> messenger.proto.xmpp.errors (Runtime module namespace reference)
- messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask - **INHERITS** -> messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.AskSubscriptionTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask - **INHERITS** -> messenger.proto.xmpp.contacts.roster_tasks.RosterItemTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.SyncSubscriptionTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.CLIENT_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask - **INHERITS** -> messenger.proto.xmpp.contacts.roster_tasks.SyncSubscriptionTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.TaskResult - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks._SUB - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask - **INHERITS** -> messenger.proto.xmpp.contacts.sub_tasks._ChangeSubscriptionTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask.isInstantaneous (Runtime class dictionary)
- messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.sub_tasks.CancelSubscriptionTask._doRun (Runtime class dictionary)