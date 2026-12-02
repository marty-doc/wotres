# shared_utils.account_helpers.ClientInvitations

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/shared_utils.account_helpers.ClientInvitations
- **Objects:** 35
- **Updated:** 2026-12-02 11:22:44

## Objects

### shared_utils.account_helpers.ClientInvitations

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/shared_utils/account_helpers/ClientInvitations.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AccountCommands", 
    "BigWorld", 
    "ClientInvitations", 
    "INVITATION_STATUS", 
    "InvitationScope", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "ReplayClientInvitations", 
    "UniqueId", 
    "absolute_import", 
    "getCurrentTimestamp", 
    "getServerUTCTime", 
    "namedtuple", 
    "partial", 
    "safeCancelCallback", 
    "viewvalues"
  ]
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.ClientInvitations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ClientInvitations__onInviteExpired", 
    "_cancelInvitations", 
    "_clearExpiryCallback", 
    "_loadExpiryCallback", 
    "_onInvitationResponseReceived", 
    "acceptInvitation", 
    "clear", 
    "declineInvitation", 
    "getInvites", 
    "onProxyBecomeNonPlayer", 
    "onProxyBecomePlayer", 
    "processInvitations", 
    "sendInvitation", 
    "setProxy"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.ClientInvitations._ClientInvitations__onInviteExpired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inviteId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### shared_utils.account_helpers.ClientInvitations.ClientInvitations._cancelInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.ClientInvitations._clearExpiryCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### shared_utils.account_helpers.ClientInvitations.ClientInvitations._loadExpiryCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### shared_utils.account_helpers.ClientInvitations.ClientInvitations._onInvitationResponseReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newStatus, invitationId, senderID, callback, _, code, errStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.acceptInvitation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.declineInvitation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.getInvites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.onProxyBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.onProxyBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.processInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invitations, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.sendInvitation

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.ClientInvitations.setProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.INVITATION_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ACCEPTED", 
    "CANCELED", 
    "DECLINED", 
    "ERROR", 
    "PENDING", 
    "POSTPONED", 
    "REVOKED"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.InvitationScope

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ACCOUNT", 
    "AVATAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### shared_utils.account_helpers.ClientInvitations.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### shared_utils.account_helpers.ClientInvitations.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.ReplayClientInvitations

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "processInvitations"
  ], 
  "bases": [
    "shared_utils.account_helpers.ClientInvitations.ClientInvitations"
  ]
}

**Additional Topics:** Equipment and Consumables, Replays and Battle Recording

### shared_utils.account_helpers.ClientInvitations.ReplayClientInvitations.processInvitations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invitations, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.ReplayClientInvitations"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Replays and Battle Recording

### shared_utils.account_helpers.ClientInvitations.UniqueId

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

UniqueId(id, senderID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "senderID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.UniqueId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.UniqueId"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.UniqueId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new UniqueId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.UniqueId"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.UniqueId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new UniqueId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "shared_utils.account_helpers.ClientInvitations.UniqueId"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.UniqueId.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "shared_utils.account_helpers.ClientInvitations.UniqueId"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.UniqueId.senderID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "shared_utils.account_helpers.ClientInvitations.UniqueId"
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.getCurrentTimestamp

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### shared_utils.account_helpers.ClientInvitations.safeCancelCallback

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (callbackID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### shared_utils.account_helpers.ClientInvitations.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations._loadExpiryCallback (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations.declineInvitation (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations.sendInvitation (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations._cancelInvitations (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations.processInvitations (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations._ClientInvitations__onInviteExpired (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations.onProxyBecomeNonPlayer (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations.onProxyBecomePlayer (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations._onInvitationResponseReceived (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations.clear (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations.getInvites (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations.acceptInvitation (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations.setProxy (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.ClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations._clearExpiryCallback (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.account_helpers.ClientInvitations.UniqueId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- shared_utils.account_helpers.ClientInvitations.UniqueId - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.UniqueId._make (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.UniqueId - **DECLARES_PROPERTY** -> shared_utils.account_helpers.ClientInvitations.UniqueId.senderID (Runtime property descriptor)
- shared_utils.account_helpers.ClientInvitations.UniqueId - **DECLARES_PROPERTY** -> shared_utils.account_helpers.ClientInvitations.UniqueId.id (Runtime property descriptor)
- shared_utils.account_helpers.ClientInvitations.UniqueId - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.UniqueId._replace (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations.UniqueId - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.UniqueId._asdict (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- shared_utils.account_helpers.ClientInvitations.InvitationScope - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- shared_utils.account_helpers.ClientInvitations.ReplayClientInvitations - **INHERITS** -> shared_utils.account_helpers.ClientInvitations.ClientInvitations (Runtime class __bases__)
- shared_utils.account_helpers.ClientInvitations.ReplayClientInvitations - **DECLARES_METHOD** -> shared_utils.account_helpers.ClientInvitations.ReplayClientInvitations.processInvitations (Runtime class dictionary)
- shared_utils.account_helpers.ClientInvitations - **IMPORTS** -> BigWorld (Runtime module namespace reference)