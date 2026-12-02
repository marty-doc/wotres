# messenger.proto.bw_chat2.VOIPChatProvider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw_chat2.VOIPChatProvider
- **Objects:** 30
- **Updated:** 2026-12-02 11:21:56

## Objects

### messenger.proto.bw_chat2.VOIPChatProvider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/VOIPChatProvider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "IVOIPChatProvider", 
    "LOG_NOTE", 
    "LOG_WARNING", 
    "VOIPChatProvider", 
    "_ACTIONS", 
    "_EMPTY_CHANNELS_PARAMS", 
    "_LIMITS", 
    "absolute_import", 
    "bw2_provider", 
    "errors", 
    "g_messengerEvents", 
    "messageArgs"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getChannelParams", 
    "logVivoxLogin", 
    "requestCredentials"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider.getChannelParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider.logVivoxLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider.requestCredentials

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.VOIPChatProvider.LOG_NOTE

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Logging and Diagnostics

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_VOIPChatProvider__onChannelAvailable", 
    "_VOIPChatProvider__onChannelLost", 
    "_onResponseFailure", 
    "_onResponseSuccess", 
    "clear", 
    "getChannelParams", 
    "leave", 
    "logVivoxLogin", 
    "registerHandlers", 
    "requestCredentials", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseDictHandler", 
    "messenger.proto.interfaces.IVOIPChatProvider"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._VOIPChatProvider__onChannelAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._VOIPChatProvider__onChannelLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._onResponseFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._onResponseSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.getChannelParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.logVivoxLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.requestCredentials

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS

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

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider._LIMITS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ADMIN_COMMANDS_FROM_CLIENT_COOLDOWN_SEC", 
    "BATTLE_CHANNEL_MESSAGE_MAX_SIZE", 
    "BATTLE_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "BROADCASTS_FROM_CLIENT_COOLDOWN_SEC", 
    "FIND_USERS_BY_NAME_MAX_RESULT_SIZE", 
    "FIND_USERS_BY_NAME_REQUEST_COOLDOWN_SEC", 
    "UNIT_CHANNEL_MESSAGE_MAX_SIZE", 
    "UNIT_CHAT_HISTORY_ON_SERVER_MAX_LEN", 
    "VOIP_CREDENTIALS_REQUEST_COOLDOWN_SEC"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.messageArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.bw_chat2.VOIPChatProvider - **IMPORTS** -> messenger.proto.bw_chat2.errors (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatProvider - **IMPORTS** -> messenger.proto.bw_chat2.provider (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider.requestCredentials (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider.logVivoxLogin (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.IVOIPChatProvider.getChannelParams (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.getActionName (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider._ACTIONS.isBattleChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **INHERITS** -> messenger.proto.bw_chat2.provider.ResponseDictHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **INHERITS** -> messenger.proto.interfaces.IVOIPChatProvider (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.leave (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.requestCredentials (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._onResponseSuccess (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._VOIPChatProvider__onChannelLost (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider._VOIPChatProvider__onChannelAvailable (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.logVivoxLogin (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.unregisterHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.registerHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.VOIPChatProvider.getChannelParams (Runtime class dictionary)