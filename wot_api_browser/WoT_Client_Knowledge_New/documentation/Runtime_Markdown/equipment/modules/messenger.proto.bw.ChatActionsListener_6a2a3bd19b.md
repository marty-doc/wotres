# messenger.proto.bw.ChatActionsListener

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw.ChatActionsListener
- **Objects:** 8
- **Updated:** 2026-12-02 11:21:54

## Objects

### messenger.proto.bw.ChatActionsListener

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw/ChatActionsListener.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ChatActionsListener", 
    "LOG_ERROR", 
    "absolute_import", 
    "chatManager"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ChatActionsListener.ChatActionsListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "addListener", 
    "handleChatActionFailureEvent", 
    "removeAllListeners", 
    "removeListener"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ChatActionsListener.ChatActionsListener.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ChatActionsListener.ChatActionsListener.handleChatActionFailureEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionResponse, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.ChatActionsListener.ChatActionsListener.removeAllListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ChatActionsListener.ChatActionsListener.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ChatActionsListener.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ChatActionsListener.chatManager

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

**Additional Topics:** Social Features and Communication, Events and Handlers

## Relationships

- messenger.proto.bw.ChatActionsListener.ChatActionsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChatActionsListener.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ChatActionsListener.ChatActionsListener.addListener (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ChatActionsListener.ChatActionsListener.handleChatActionFailureEvent (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ChatActionsListener.ChatActionsListener.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ChatActionsListener.ChatActionsListener.removeListener (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener - **EXPOSES_RUNTIME_INSTANCE** -> ChatManager.ChatManager (Instance found in module global namespace)