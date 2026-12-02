# messenger.proto.xmpp.contacts.tasks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.xmpp.contacts.tasks
- **Objects:** 119
- **Updated:** 2026-12-02 11:22:00

## Objects

### messenger.proto.xmpp.contacts.tasks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/xmpp/contacts/tasks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "CONST_CONTAINER", 
    "ClientHolder", 
    "ContactTask", 
    "ContactTaskQueue", 
    "Event", 
    "IQTask", 
    "IQ_TYPE", 
    "MessengerStorageDescriptor", 
    "PROTO_TYPE", 
    "SeqTask", 
    "SeqTaskQueue", 
    "TaskResult", 
    "UsersStorage", 
    "_LOG_AREA", 
    "_ShadowPath", 
    "_Task", 
    "absolute_import", 
    "defaultdict", 
    "g_logOutput", 
    "g_messengerEvents", 
    "namedtuple"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.ClientHolder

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

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.tasks.ClientHolder._clearClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ClientHolder"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.tasks.ClientHolder._client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ClientHolder"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.tasks.ClientHolder._setClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ClientHolder"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.tasks.ClientHolder.client

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ClientHolder"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.tasks.ContactTask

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

### messenger.proto.xmpp.contacts.tasks.ContactTask._doNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.xmpp.contacts.tasks.ContactTask._doSync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.tasks.ContactTask._getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.ContactTask.canShadowMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios

### messenger.proto.xmpp.contacts.tasks.ContactTask.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.ContactTask.clone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.ContactTask.createSeqTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.ContactTask.getContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.proto.xmpp.contacts.tasks.ContactTask.getJID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.ContactTask.sync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTask"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_ContactTaskQueue__isSuspend", 
    "_ContactTaskQueue__pending", 
    "_ContactTaskQueue__queue", 
    "_ContactTaskQueue__syncByIQ", 
    "_doRunFirstTask", 
    "_getIQGenerator", 
    "_getSyncGenerator", 
    "_handleTasksResult", 
    "_notifyShadowDone", 
    "_notifyShadowFail", 
    "addTasks", 
    "clear", 
    "handleIQ", 
    "onSeqTaskRequested", 
    "release", 
    "removeTasks", 
    "runFirstTask", 
    "setIQ", 
    "suspend", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue._doRunFirstTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue._getIQGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue._getSyncGenerator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, name, groups, sub, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue._handleTasksResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, generator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue._notifyShadowDone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (jid, shadowPath)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue._notifyShadowFail

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (jid, shadowPath, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.addTasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.removeTasks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.runFirstTask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, jid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.setIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, jid, context)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.sync

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.ContactTaskQueue"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.IQTask

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_doRun", 
    "_error", 
    "_getError", 
    "_iqID", 
    "_shadowPath", 
    "canShadowMode", 
    "clear", 
    "error", 
    "getID", 
    "getShadowData", 
    "handleIQ", 
    "result", 
    "run", 
    "set", 
    "setID", 
    "setShadowMode"
  ], 
  "bases": [
    "messenger.proto.xmpp.contacts.tasks._Task"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.IQTask._doRun

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, client)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.IQTask._getError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.IQTask.canShadowMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios

### messenger.proto.xmpp.contacts.tasks.IQTask.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.IQTask.error

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.IQTask.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.IQTask.getShadowData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.IQTask.handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.IQTask.result

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.IQTask.run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.IQTask.set

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.IQTask.setID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.IQTask.setShadowMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, isFinal)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.IQTask"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios

### messenger.proto.xmpp.contacts.tasks.IQ_TYPE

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

### messenger.proto.xmpp.contacts.tasks.MessengerStorageDescriptor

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

**Additional Topics:** Social Features and Communication, Python API and Object Model, XML and Game Configuration

### messenger.proto.xmpp.contacts.tasks.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.MessengerStorageDescriptor"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model, XML and Game Configuration

### messenger.proto.xmpp.contacts.tasks.PROTO_TYPE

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

### messenger.proto.xmpp.contacts.tasks.SeqTask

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

### messenger.proto.xmpp.contacts.tasks.SeqTask.isRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.SeqTask"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.SeqTask.sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.SeqTask"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.tasks.SeqTaskQueue

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_SeqTaskQueue__isSuspend", 
    "_SeqTaskQueue__multi", 
    "_SeqTaskQueue__onInited", 
    "_SeqTaskQueue__others", 
    "_SeqTaskQueue__queue", 
    "_SeqTaskQueue__wait", 
    "addMultiRq", 
    "fini", 
    "handleIQ", 
    "init", 
    "isInited", 
    "onInited", 
    "release", 
    "suspend", 
    "sync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.SeqTaskQueue._SeqTaskQueue__onInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.SeqTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.addMultiRq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, task)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.SeqTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.SeqTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.handleIQ

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iqID, iqType, pyGlooxTag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.SeqTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *queue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.SeqTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.isInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.SeqTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.SeqTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.suspend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.SeqTaskQueue"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.sync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.SeqTaskQueue"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Matchmaker and Matchmaking

### messenger.proto.xmpp.contacts.tasks.TaskResult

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

### messenger.proto.xmpp.contacts.tasks.UsersStorage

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

### messenger.proto.xmpp.contacts.tasks.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks._LOG_AREA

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

### messenger.proto.xmpp.contacts.tasks._ShadowPath

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

_ShadowPath(actionID, isFinal)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "actionID", 
    "isFinal"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.contacts.tasks._ShadowPath._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks._ShadowPath"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.contacts.tasks._ShadowPath._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new _ShadowPath object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks._ShadowPath"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.contacts.tasks._ShadowPath._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new _ShadowPath object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks._ShadowPath"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.contacts.tasks._ShadowPath.actionID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.tasks._ShadowPath"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.contacts.tasks._ShadowPath.isFinal

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.xmpp.contacts.tasks._ShadowPath"
}

**Additional Topics:** Social Features and Communication, File System and Packages

### messenger.proto.xmpp.contacts.tasks._Task

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_result", 
    "clear", 
    "isInstantaneous", 
    "isRunning", 
    "run", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.xmpp.gloox_wrapper.ClientHolder"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks._Task.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks._Task"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks._Task.isInstantaneous

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks._Task"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks._Task.isRunning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks._Task"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks._Task.run

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks._Task"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.xmpp.contacts.tasks.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.xmpp.contacts.tasks.defaultdict"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.g_logOutput

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "messenger.proto.xmpp.log_output._LogOutputDecorator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.xmpp.contacts.tasks.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.xmpp.contacts.tasks.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks.defaultdict - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.defaultdict.copy (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks._LOG_AREA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks.IQTask - **INHERITS** -> messenger.proto.xmpp.contacts.tasks._Task (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask.set (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask.run (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask.getShadowData (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask.getID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask.setShadowMode (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask.result (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask.canShadowMode (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask.setID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask._doRun (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask._getError (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.IQTask.error (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.IQ_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks.TaskResult - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks - **EXPOSES_RUNTIME_INSTANCE** -> messenger.proto.xmpp.log_output._LogOutputDecorator (Instance found in module global namespace)
- messenger.proto.xmpp.contacts.tasks.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks._ShadowPath - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks._ShadowPath - **DECLARES_PROPERTY** -> messenger.proto.xmpp.contacts.tasks._ShadowPath.isFinal (Runtime property descriptor)
- messenger.proto.xmpp.contacts.tasks._ShadowPath - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks._ShadowPath._make (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks._ShadowPath - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks._ShadowPath._replace (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks._ShadowPath - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks._ShadowPath._asdict (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks._ShadowPath - **DECLARES_PROPERTY** -> messenger.proto.xmpp.contacts.tasks._ShadowPath.actionID (Runtime property descriptor)
- messenger.proto.xmpp.contacts.tasks.SeqTask - **INHERITS** -> messenger.proto.xmpp.contacts.tasks.IQTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks.SeqTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.SeqTask.isRequired (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.SeqTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.SeqTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.MessengerStorageDescriptor.get (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER.getIterator (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER.hasValue (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER.ALL (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.CONST_CONTAINER.hasKey (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ClientHolder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ClientHolder.client (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ClientHolder._client (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ClientHolder._setClient (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ClientHolder - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ClientHolder._clearClient (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.getGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.reduce (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.all (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.getUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.removeUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.getCount (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.removeTags (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.setUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.addUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.getList (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.switch (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.UsersStorage - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTask - **INHERITS** -> messenger.proto.xmpp.contacts.tasks.IQTask (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTask._doSync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTask.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTask.createSeqTask (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTask._doNotify (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTask.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTask.getJID (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTask.canShadowMode (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTask.getContext (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTask._getUser (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTask - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTask.clone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.SeqTaskQueue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks.SeqTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.isInited (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.SeqTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.suspend (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.SeqTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.init (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.SeqTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.SeqTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.fini (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.SeqTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.SeqTaskQueue._SeqTaskQueue__onInited (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.SeqTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.SeqTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.release (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.SeqTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.SeqTaskQueue.addMultiRq (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks._Task - **INHERITS** -> messenger.proto.xmpp.gloox_wrapper.ClientHolder (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks._Task - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks._Task.isRunning (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks._Task - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks._Task.isInstantaneous (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks._Task - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks._Task.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks._Task - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks._Task.run (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.suspend (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.removeTasks (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.addTasks (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.sync (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.setIQ (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue._notifyShadowDone (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.runFirstTask (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue._notifyShadowFail (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue._doRunFirstTask (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue._handleTasksResult (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue._getIQGenerator (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.clear (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.handleIQ (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue._getSyncGenerator (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks.ContactTaskQueue - **DECLARES_METHOD** -> messenger.proto.xmpp.contacts.tasks.ContactTaskQueue.release (Runtime class dictionary)
- messenger.proto.xmpp.contacts.tasks - **IMPORTS** -> Event (Runtime module namespace reference)