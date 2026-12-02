# messenger.proto.xmpp.contacts.note_tasks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.contacts.note_tasks
- **Objects:** 50
- **Updated:** 2026-12-02 11:21:59

## Objects

### messenger.proto.xmpp.contacts.note_tasks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/contacts/note_tasks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CLIENT_ACTION_ID", 
    "CONTACT_LIMIT", 
    "ContactTask", 
    "NotesListTask", 
    "RemoveNoteTask", 
    "RemoveNotesTask", 
    "SeqTask", 
    "SetNoteTask", 
    "SharedUserEntity", 
    "SoftException", 
    "TaskResult", 
    "USER_ACTION_ID", 
    "USER_TAG", 
    "_NoteTask", 
    "absolute_import", 
    "canNoteAutoDelete", 
    "contact_note", 
    "errors", 
    "g_messengerEvents"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.CLIENT_ACTION_ID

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

### messenger.proto.xmpp.contacts.note_tasks.CONTACT_LIMIT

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

### messenger.proto.xmpp.contacts.note_tasks.ContactTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_doNotify", 
    "_doSync", 
    "_getUser", 
    "_jid", 
    "_name", 
    "canShadowMode", 
    "clear", 
    "clone", 
    "createSeqTask", 
    "getContext", 
    "getJID", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.IQTask"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.ContactTask._doNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.contacts.note_tasks.ContactTask._doSync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.note_tasks.ContactTask._getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.canShadowMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.clone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.createSeqTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.getJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.ContactTask.sync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.note_tasks.NotesListTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_doRun", 
    "_offset", 
    "isRequired", 
    "result"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.SeqTask"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.NotesListTask._doRun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.NotesListTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.NotesListTask.isRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.NotesListTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.NotesListTask.result

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.NotesListTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_doRun", 
    "_getError", 
    "result"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.note_tasks._NoteTask"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask._doRun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask._getError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask.result

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_doRun", 
    "result"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.SeqTask"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask._doRun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask.result

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.SeqTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isRequired", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.IQTask"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.SeqTask.isRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SeqTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.SeqTask.sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SeqTask"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.note_tasks.SetNoteTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_doRun", 
    "_getError", 
    "_text", 
    "result"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.note_tasks._NoteTask"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.SetNoteTask._doRun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SetNoteTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.SetNoteTask._getError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SetNoteTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.SetNoteTask.result

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SetNoteTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_gos", 
    "clear", 
    "getGOS", 
    "isOnline", 
    "update"
  ], 
  "bases": [
    "messenger.proto.entities.LobbyUserEntity"
  ]
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.getGOS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.isOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components

### messenger.proto.xmpp.contacts.note_tasks.SoftException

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

**Additional Topics:** Social Features and Communication, Logging and Diagnostics

### messenger.proto.xmpp.contacts.note_tasks.TaskResult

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

### messenger.proto.xmpp.contacts.note_tasks.USER_ACTION_ID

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

### messenger.proto.xmpp.contacts.note_tasks.USER_TAG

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

### messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterAllContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterClosedContactsTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterSharedTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterToRemoveTags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks.USER_TAG"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks._NoteTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_doSync", 
    "_update", 
    "sync"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks.ContactTask"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks._NoteTask._doSync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks._NoteTask"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.note_tasks._NoteTask._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, note)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks._NoteTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.note_tasks._NoteTask.sync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.note_tasks._NoteTask"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.note_tasks.canNoteAutoDelete

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (contact)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.contacts.note_tasks.NotesListTask - **INHERITS** -> messenger.proto.xmpp.contacts.tasks.SeqTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.NotesListTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.NotesListTask.isRequired (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.NotesListTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.NotesListTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.NotesListTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.NotesListTask.result (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks - **IMPORTS** -> messenger.proto.xmpp.errors (Runtime module namespace reference)
- messenger.proto.xmpp.contacts.note_tasks.SeqTask - **INHERITS** -> messenger.proto.xmpp.contacts.tasks.IQTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.SeqTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.SeqTask.isRequired (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SeqTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.SeqTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.CLIENT_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks - **IMPORTS** -> messenger.proto.xmpp.extensions.contact_note (Runtime module namespace reference)
- messenger.proto.xmpp.contacts.note_tasks.SetNoteTask - **INHERITS** -> messenger.proto.xmpp.contacts.note_tasks._NoteTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.SetNoteTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.SetNoteTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SetNoteTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.SetNoteTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SetNoteTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.SetNoteTask.result (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask - **INHERITS** -> messenger.proto.xmpp.contacts.tasks.IQTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.ContactTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.ContactTask.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.ContactTask.createSeqTask (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.ContactTask._doNotify (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.ContactTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.ContactTask.getJID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.ContactTask.canShadowMode (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.ContactTask.getContext (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.ContactTask._getUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.ContactTask.clone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks._NoteTask - **INHERITS** -> messenger.proto.xmpp.contacts.tasks.ContactTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks._NoteTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks._NoteTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks._NoteTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks._NoteTask._update (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks._NoteTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks._NoteTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity - **INHERITS** -> messenger.proto.entities.LobbyUserEntity (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.isOnline (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.getGOS (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.SharedUserEntity.update (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask - **INHERITS** -> messenger.proto.xmpp.contacts.note_tasks._NoteTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask.result (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.RemoveNoteTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.TaskResult - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask - **INHERITS** -> messenger.proto.xmpp.contacts.tasks.SeqTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.RemoveNotesTask.result (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.USER_TAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterToRemoveTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterAllContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterSharedTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.USER_TAG - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.note_tasks.USER_TAG.filterClosedContactsTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.note_tasks.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- messenger.proto.xmpp.contacts.note_tasks.CONTACT_LIMIT - **INHERITS** -> __builtin__.object (Runtime class __bases__)