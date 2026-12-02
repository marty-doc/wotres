# messenger.proto.events

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.events
- **Objects:** 22
- **Updated:** 2026-12-02 11:21:57

## Objects

### messenger.proto.events

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/events.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ChannelEvents", 
    "Event", 
    "MemberEvents", 
    "_ChannelsSharedEvents", 
    "_MessengerEvents", 
    "_ServiceChannelEvents", 
    "_ShadowEvents", 
    "_UsersSharedEvents", 
    "_VOIPSharedEvents", 
    "absolute_import", 
    "g_messengerEvents"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events.ChannelEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ChannelEvents__eventManager", 
    "clear", 
    "onChannelInfoUpdated", 
    "onConnectStateChanged", 
    "onMemberStatusChanged", 
    "onMembersListChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events.ChannelEvents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.events.ChannelEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events.MemberEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_MemberEvents__eventManager", 
    "clear", 
    "onMemberStatusChanged"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events.MemberEvents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.events.MemberEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._ChannelsSharedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ChannelsSharedEvents__eventManager", 
    "clear", 
    "onChannelDestroyed", 
    "onChannelInfoUpdated", 
    "onChannelInited", 
    "onCommandReceived", 
    "onConnectStateChanged", 
    "onConnectingToSecureChannel", 
    "onHistoryReceived", 
    "onMessageReceived", 
    "onPlayerEnterChannelByAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._ChannelsSharedEvents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.events._ChannelsSharedEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._MessengerEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_MessengerEvents__channels", 
    "_MessengerEvents__serviceChannel", 
    "_MessengerEvents__shadow", 
    "_MessengerEvents__users", 
    "_MessengerEvents__voip", 
    "channels", 
    "clear", 
    "onCustomMessage", 
    "onErrorReceived", 
    "onLockPopUpMessages", 
    "onPluginConnectFailed", 
    "onPluginConnected", 
    "onPluginDisconnected", 
    "onUnlockPopUpMessages", 
    "serviceChannel", 
    "shadow", 
    "users", 
    "voip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._MessengerEvents.channels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.events._MessengerEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._MessengerEvents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.events._MessengerEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._MessengerEvents.serviceChannel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.events._MessengerEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._MessengerEvents.shadow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.events._MessengerEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._MessengerEvents.users

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.events._MessengerEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._MessengerEvents.voip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.events._MessengerEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._ServiceChannelEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ServiceChannelEvents__eventManager", 
    "clear", 
    "onChatMessageReceived", 
    "onClientMessageReceived", 
    "onCustomMessageDataReceived", 
    "onServerMessageReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._ServiceChannelEvents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.events._ServiceChannelEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._ShadowEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ShadowEvents__eventManager", 
    "clear", 
    "onActionDone", 
    "onActionFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._ShadowEvents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.events._ShadowEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._UsersSharedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_UsersSharedEvents__eventManager", 
    "clear", 
    "onBattleUserActionReceived", 
    "onClanMembersListChanged", 
    "onEmptyGroupsChanged", 
    "onFindUsersComplete", 
    "onFindUsersFailed", 
    "onFriendsReceived", 
    "onFriendshipRequestsAdded", 
    "onFriendshipRequestsUpdated", 
    "onIgnoredReceived", 
    "onMutedReceived", 
    "onNotesListReceived", 
    "onUserActionReceived", 
    "onUserStatusUpdated", 
    "onUsersListReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._UsersSharedEvents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.events._UsersSharedEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._VOIPSharedEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_VOIPSharedEvents__eventManager", 
    "clear", 
    "onCaptureDeviceSetFailed", 
    "onChannelAvailable", 
    "onChannelEntered", 
    "onChannelLeft", 
    "onChannelLost", 
    "onCredentialFailed", 
    "onCredentialReceived", 
    "onPlayerSpeaking", 
    "onVoiceChatInitFailed", 
    "onVoiceChatInitSucceeded"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.events._VOIPSharedEvents.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.events._VOIPSharedEvents"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

## Relationships

- messenger.proto.events.MemberEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.events.MemberEvents - **DECLARES_METHOD** -> messenger.proto.events.MemberEvents.clear (Runtime class dictionary)
- messenger.proto.events._ChannelsSharedEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.events._ChannelsSharedEvents - **DECLARES_METHOD** -> messenger.proto.events._ChannelsSharedEvents.clear (Runtime class dictionary)
- messenger.proto.events._ServiceChannelEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.events._ServiceChannelEvents - **DECLARES_METHOD** -> messenger.proto.events._ServiceChannelEvents.clear (Runtime class dictionary)
- messenger.proto.events._VOIPSharedEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.events._VOIPSharedEvents - **DECLARES_METHOD** -> messenger.proto.events._VOIPSharedEvents.clear (Runtime class dictionary)
- messenger.proto.events._ShadowEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.events._ShadowEvents - **DECLARES_METHOD** -> messenger.proto.events._ShadowEvents.clear (Runtime class dictionary)
- messenger.proto.events._MessengerEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.events._MessengerEvents - **DECLARES_PROPERTY** -> messenger.proto.events._MessengerEvents.serviceChannel (Runtime property descriptor)
- messenger.proto.events._MessengerEvents - **DECLARES_PROPERTY** -> messenger.proto.events._MessengerEvents.users (Runtime property descriptor)
- messenger.proto.events._MessengerEvents - **DECLARES_METHOD** -> messenger.proto.events._MessengerEvents.clear (Runtime class dictionary)
- messenger.proto.events._MessengerEvents - **DECLARES_PROPERTY** -> messenger.proto.events._MessengerEvents.channels (Runtime property descriptor)
- messenger.proto.events._MessengerEvents - **DECLARES_PROPERTY** -> messenger.proto.events._MessengerEvents.voip (Runtime property descriptor)
- messenger.proto.events._MessengerEvents - **DECLARES_PROPERTY** -> messenger.proto.events._MessengerEvents.shadow (Runtime property descriptor)
- messenger.proto.events.ChannelEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.events.ChannelEvents - **DECLARES_METHOD** -> messenger.proto.events.ChannelEvents.clear (Runtime class dictionary)
- messenger.proto.events - **IMPORTS** -> Event (Runtime module namespace reference)
- messenger.proto.events._UsersSharedEvents - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.events._UsersSharedEvents - **DECLARES_METHOD** -> messenger.proto.events._UsersSharedEvents.clear (Runtime class dictionary)