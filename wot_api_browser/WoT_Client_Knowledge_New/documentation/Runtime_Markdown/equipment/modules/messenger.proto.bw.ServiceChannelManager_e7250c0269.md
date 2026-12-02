# messenger.proto.bw.ServiceChannelManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw.ServiceChannelManager
- **Objects:** 56
- **Updated:** 2026-12-02 11:21:54

## Objects

### messenger.proto.bw.ServiceChannelManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw/ServiceChannelManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "CHAT_ACTIONS", 
    "ChatActionsListener", 
    "IS_DEVELOPMENT", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_DEBUG", 
    "LOG_WARNING", 
    "MESSENGER_SCOPE", 
    "SCH_CLIENT_MSG_TYPE", 
    "SCH_MSGS_MAX_LENGTH", 
    "SequenceIDGenerator", 
    "ServiceChannelManager", 
    "ServiceChannelMessage", 
    "absolute_import", 
    "adisp_process", 
    "collectMessengerClientFormatter", 
    "collectMessengerServerFormatter", 
    "deque", 
    "g_messengerEvents", 
    "getCache", 
    "initRegistrationFormatters"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ChatActionsListener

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

### messenger.proto.bw.ServiceChannelManager.ChatActionsListener.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ServiceChannelManager.ChatActionsListener.handleChatActionFailureEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionResponse, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ChatActionsListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ChatActionsListener.removeAllListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ServiceChannelManager.ChatActionsListener.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ServiceChannelManager.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.MESSENGER_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "BATTLE", 
    "LOBBY", 
    "LOGIN", 
    "UNKNOWN"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.SCH_MSGS_MAX_LENGTH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

250

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ServiceChannelManager__addClientMessage", 
    "_ServiceChannelManager__addServerMessage", 
    "_handleUnreadMessage", 
    "addListeners", 
    "clear", 
    "getMessage", 
    "getReadMessages", 
    "getUnreadCount", 
    "handleUnreadMessages", 
    "onReceivePersonalSysMessage", 
    "onReceiveSysMessage", 
    "pushClientMessage", 
    "pushClientSysMessage", 
    "requestLastServiceMessages", 
    "resetUnreadCount", 
    "switch"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager._ServiceChannelManager__addClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager._ServiceChannelManager__addServerMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager._handleUnreadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isServerMsg, clientID, formatted, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.getReadMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.getUnreadCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.handleUnreadMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.onReceivePersonalSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.onReceiveSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.pushClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.pushClientSysMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.requestLastServiceMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.resetUnreadCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "fromChatAction", 
    "isHighImportance"
  ], 
  "bases": [
    "messenger.proto.bw.wrappers._ServiceChannelData"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage.fromChatAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage.isHighImportance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.collectMessengerClientFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msgType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.collectMessengerServerFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msgType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.deque

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

deque([iterable[, maxlen]]) --> deque object

Build an ordered collection with optimized access from its endpoints.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "append", 
    "appendleft", 
    "clear", 
    "count", 
    "extend", 
    "extendleft", 
    "maxlen", 
    "pop", 
    "popleft", 
    "remove", 
    "reverse", 
    "rotate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.getCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.initRegistrationFormatters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- messenger.proto.bw.ServiceChannelManager.ChatActionsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ChatActionsListener.addListener (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ChatActionsListener.handleChatActionFailureEvent (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ChatActionsListener.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ChatActionsListener.removeListener (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.deque - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.deque.extend (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.deque - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.deque.appendleft (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.deque - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.deque.popleft (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.deque - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.deque.pop (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.deque - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.deque.remove (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.deque - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.deque.append (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.deque - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.deque.reverse (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.deque - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.deque.count (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.deque - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.deque.rotate (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.deque - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.deque.clear (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.deque - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.deque.extendleft (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- messenger.proto.bw.ServiceChannelManager.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator - **DECLARES_PROPERTY** -> messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.max (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.clear (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.next (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator - **DECLARES_PROPERTY** -> messenger.proto.bw.ServiceChannelManager.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- messenger.proto.bw.ServiceChannelManager.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **INHERITS** -> messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.pushClientSysMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.handleUnreadMessages (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.requestLastServiceMessages (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.onReceivePersonalSysMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.resetUnreadCount (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.getReadMessages (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.pushClientMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager._ServiceChannelManager__addServerMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.addListeners (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.onReceiveSysMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.getUnreadCount (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.clear (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.switch (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager.getMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager._handleUnreadMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelManager._ServiceChannelManager__addClientMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage - **INHERITS** -> messenger.proto.bw.wrappers._ServiceChannelData (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage - **DECLARES_PROPERTY** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage.isHighImportance (Runtime property descriptor)
- messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.ServiceChannelMessage.fromChatAction (Runtime class dictionary)