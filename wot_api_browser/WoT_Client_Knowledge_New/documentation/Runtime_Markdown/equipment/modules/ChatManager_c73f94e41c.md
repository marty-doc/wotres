# ChatManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/ChatManager
- **Objects:** 18
- **Updated:** 2026-12-02 10:56:45

## Objects

### ChatManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/ChatManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CHAT_ACTIONS", 
    "CHAT_CHANNEL_BATTLE", 
    "CHAT_CHANNEL_BATTLE_TEAM", 
    "ChatManager", 
    "Event", 
    "Singleton", 
    "absolute_import", 
    "chatManager"
  ]
}

**Additional Topics:** Social Features and Communication

### ChatManager.CHAT_CHANNEL_BATTLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### ChatManager.CHAT_CHANNEL_BATTLE_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### ChatManager.ChatManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_ChatManager__cleanupMyCallbacks", 
    "_ChatManager__getChatActionCallbacks", 
    "_ChatManager__onChannelsListReceived", 
    "_ChatManager__setProxyChatActionsCallbacks", 
    "_ChatManager__setupMyCallbacks", 
    "_singleton_init", 
    "instance", 
    "subscribeChatAction", 
    "switchPlayerProxy", 
    "unsubcribeAllChatActions", 
    "unsubscribeChatAction"
  ], 
  "bases": [
    "Singleton.Singleton"
  ]
}

**Additional Topics:** Social Features and Communication

### ChatManager.ChatManager._ChatManager__cleanupMyCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChatManager.ChatManager"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### ChatManager.ChatManager._ChatManager__getChatActionCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action, channelId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChatManager.ChatManager"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### ChatManager.ChatManager._ChatManager__onChannelsListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatActionData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChatManager.ChatManager"
}

**Additional Topics:** Social Features and Communication

### ChatManager.ChatManager._ChatManager__setProxyChatActionsCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callbacks)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChatManager.ChatManager"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### ChatManager.ChatManager._ChatManager__setupMyCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChatManager.ChatManager"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, Social Features and Communication

### ChatManager.ChatManager._singleton_init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChatManager.ChatManager"
}

**Additional Topics:** Social Features and Communication

### ChatManager.ChatManager.instance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChatManager.ChatManager"
}

**Additional Topics:** Social Features and Communication

### ChatManager.ChatManager.subscribeChatAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChatManager.ChatManager"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### ChatManager.ChatManager.switchPlayerProxy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChatManager.ChatManager"
}

**Additional Topics:** Social Features and Communication

### ChatManager.ChatManager.unsubcribeAllChatActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChatManager.ChatManager"
}

**Additional Topics:** Social Features and Communication

### ChatManager.ChatManager.unsubscribeChatAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChatManager.ChatManager"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### ChatManager.Singleton

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_singleton_init"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### ChatManager.Singleton._singleton_init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "ChatManager.Singleton"
}

**Additional Topics:** Social Features and Communication

### ChatManager.chatManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    {
      "name": "battleCommonChannelID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "playerProxy", 
      "type": "Account.PlayerAccount"
    }, 
    {
      "name": "_ChatManager__chatActionCallbacks", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "battleTeamChannelID", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "ChatManager.ChatManager"
}

**Additional Topics:** Social Features and Communication

## Relationships

- ChatManager.Singleton - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- ChatManager.Singleton - **DECLARES_METHOD** -> ChatManager.Singleton._singleton_init (Runtime class dictionary)
- ChatManager.ChatManager - **INHERITS** -> Singleton.Singleton (Runtime class __bases__)
- ChatManager.ChatManager - **DECLARES_METHOD** -> ChatManager.ChatManager._ChatManager__setupMyCallbacks (Runtime class dictionary)
- ChatManager.ChatManager - **DECLARES_METHOD** -> ChatManager.ChatManager._ChatManager__getChatActionCallbacks (Runtime class dictionary)
- ChatManager.ChatManager - **DECLARES_METHOD** -> ChatManager.ChatManager._ChatManager__cleanupMyCallbacks (Runtime class dictionary)
- ChatManager.ChatManager - **DECLARES_METHOD** -> ChatManager.ChatManager._singleton_init (Runtime class dictionary)
- ChatManager.ChatManager - **DECLARES_METHOD** -> ChatManager.ChatManager._ChatManager__setProxyChatActionsCallbacks (Runtime class dictionary)
- ChatManager.ChatManager - **DECLARES_METHOD** -> ChatManager.ChatManager.unsubcribeAllChatActions (Runtime class dictionary)
- ChatManager.ChatManager - **DECLARES_METHOD** -> ChatManager.ChatManager.instance (Runtime class dictionary)
- ChatManager.ChatManager - **DECLARES_METHOD** -> ChatManager.ChatManager.switchPlayerProxy (Runtime class dictionary)
- ChatManager.ChatManager - **DECLARES_METHOD** -> ChatManager.ChatManager._ChatManager__onChannelsListReceived (Runtime class dictionary)
- ChatManager.ChatManager - **DECLARES_METHOD** -> ChatManager.ChatManager.unsubscribeChatAction (Runtime class dictionary)
- ChatManager.ChatManager - **DECLARES_METHOD** -> ChatManager.ChatManager.subscribeChatAction (Runtime class dictionary)
- ChatManager - **EXPOSES_RUNTIME_INSTANCE** -> ChatManager.ChatManager (Instance found in module global namespace)
- ChatManager - **IMPORTS** -> Event (Runtime module namespace reference)