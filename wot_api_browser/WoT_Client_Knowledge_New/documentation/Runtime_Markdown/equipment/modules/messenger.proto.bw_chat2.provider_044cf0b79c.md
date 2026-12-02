# messenger.proto.bw_chat2.provider

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw_chat2.provider
- **Objects:** 110
- **Updated:** 2026-12-02 11:21:57

## Objects

### messenger.proto.bw_chat2.provider

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/provider.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ActionsHandler", 
    "BWChatProvider", 
    "BattleReplay", 
    "BigWorld", 
    "CHAT_COMMANDS_THAT_IGNORE_COOLDOWNS", 
    "CHAT_COMMAND_COOLDOWN_TYPE_IDS", 
    "CallbackDataNames", 
    "ChatProviderReplayHelper", 
    "Event", 
    "LOG_CURRENT_EXCEPTION", 
    "LOG_ERROR", 
    "LOG_WARNING", 
    "REQUEST_SCOPE", 
    "RequestCooldownManager", 
    "ResponseDictHandler", 
    "ResponseHandler", 
    "ResponseSeqHandler", 
    "SequenceIDGenerator", 
    "_ACTIONS", 
    "_ChatCooldownManager", 
    "absolute_import", 
    "addCoolDowns", 
    "areSenderCooldownsActive", 
    "createCoolDownError", 
    "decimal_round", 
    "defaultdict", 
    "deque", 
    "g_messengerEvents", 
    "messageArgs", 
    "transport", 
    "viewitems", 
    "weakref"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.ActionsHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "clear", 
    "provider", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ActionsHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ActionsHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ActionsHandler.provider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ActionsHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ActionsHandler.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ActionsHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ActionsHandler.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ActionsHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.BWChatProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_BWChatProvider__addActionToQueue", 
    "_BWChatProvider__battleCmdCooldowns", 
    "_BWChatProvider__coolDown", 
    "_BWChatProvider__getCooldownTime", 
    "_BWChatProvider__handlers", 
    "_BWChatProvider__idGen", 
    "_BWChatProvider__isCooldownInProcess", 
    "_BWChatProvider__isEnabled", 
    "_BWChatProvider__msgFilters", 
    "_BWChatProvider__queue", 
    "_BWChatProvider__replayHelper", 
    "_BWChatProvider__sendAction", 
    "_BWChatProvider__sendActionsFromQueue", 
    "_BWChatProvider__shouldShowErrorMessage", 
    "clear", 
    "clearActionCoolDown", 
    "clearBattleActionCoolDown", 
    "doAction", 
    "filterInMessage", 
    "filterOutMessage", 
    "getActionCooldownData", 
    "goToReplay", 
    "isActionInCoolDown", 
    "onActionReceived", 
    "registerHandler", 
    "setActionCoolDown", 
    "setBattleActionCoolDown", 
    "setEnable", 
    "setFilters", 
    "unregisterHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__addActionToQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__getCooldownTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__isCooldownInProcess

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__sendAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__sendActionsFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__shouldShowErrorMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider.clearActionCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider.clearBattleActionCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.provider.BWChatProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider.filterInMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider.filterOutMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider.getActionCooldownData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Replays and Battle Recording

### messenger.proto.bw_chat2.provider.BWChatProvider.isActionInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider.onActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider.registerHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.BWChatProvider.setActionCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, coolDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider.setBattleActionCoolDown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.provider.BWChatProvider.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.BWChatProvider.unregisterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.CHAT_COMMAND_COOLDOWN_TYPE_IDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ATTENTION_TO_BLOCKED_COOLDOWN", 
    "OTHER_COMMANDS_COOLDOWN", 
    "PRIVATE_COMMANDS_COOLDOWN", 
    "SAME_COMMAND_COOLDOWN", 
    "TIMEFRAME_DATA_COOLDOWN"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.CallbackDataNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APPLY_ZOOM", 
    "BW_CHAT2_REPLAY_ACTION_RECEIVED_CALLBACK", 
    "CLIENT_VEHICLE_STATE_GROUP", 
    "DYN_SQUAD_ACCEPT_ACTION_NAME", 
    "DYN_SQUAD_REJECT_ACTION_NAME", 
    "DYN_SQUAD_SEND_ACTION_NAME", 
    "GUN_DAMAGE_SOUND", 
    "HIDE_AUTO_AIM_MARKER", 
    "HIDE_BATTLE_HINT", 
    "HINT_CLOSE", 
    "HINT_COMPLETE", 
    "HINT_HIDE", 
    "HINT_ONHIDED", 
    "HINT_SHOW", 
    "MT_CONFIG_CALLBACK", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "SHOW_AUTO_AIM_MARKER", 
    "SHOW_BATTLE_HINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ChatProviderReplayHelper__isActionWrittenToReplay", 
    "_ChatProviderReplayHelper__onActionReceivedFromReplay", 
    "_ChatProviderReplayHelper__storeUnitChatActions", 
    "clear", 
    "goToReplay", 
    "onActionReceived"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Replays and Battle Recording

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper._ChatProviderReplayHelper__isActionWrittenToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ChatProviderReplayHelper"
}

**Additional Topics:** Social Features and Communication, Replays and Battle Recording

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper._ChatProviderReplayHelper__onActionReceivedFromReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ChatProviderReplayHelper"
}

**Additional Topics:** Social Features and Communication, Replays and Battle Recording

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper._ChatProviderReplayHelper__storeUnitChatActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ChatProviderReplayHelper"
}

**Additional Topics:** Social Features and Communication, Replays and Battle Recording, Store and Purchases

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ChatProviderReplayHelper"
}

**Additional Topics:** Social Features and Communication, Replays and Battle Recording

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ChatProviderReplayHelper"
}

**Additional Topics:** Social Features and Communication, Replays and Battle Recording

### messenger.proto.bw_chat2.provider.ChatProviderReplayHelper.onActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ChatProviderReplayHelper"
}

**Additional Topics:** Social Features and Communication, Replays and Battle Recording

### messenger.proto.bw_chat2.provider.LOG_CURRENT_EXCEPTION

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tags=())

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Logging and Diagnostics

### messenger.proto.bw_chat2.provider.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Logging and Diagnostics

### messenger.proto.bw_chat2.provider.REQUEST_SCOPE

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

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.provider.RequestCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_RequestCooldownManager__getCommonCooldownTimeLeft", 
    "_showSysMessage", 
    "adjust", 
    "fireEvent", 
    "getCommonCooldown", 
    "getCoolDownMessage", 
    "getDefaultCoolDown", 
    "getTime", 
    "isInProcess", 
    "lookupName", 
    "process", 
    "reset", 
    "validate"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.provider.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.provider.RequestCooldownManager._showSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.provider.RequestCooldownManager.adjust

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.provider.RequestCooldownManager.fireEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers, Missions and Objectives

### messenger.proto.bw_chat2.provider.RequestCooldownManager.getCommonCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.provider.RequestCooldownManager.getCoolDownMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.provider.RequestCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.provider.RequestCooldownManager.getTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.provider.RequestCooldownManager.isInProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives, Platform and System Integration

### messenger.proto.bw_chat2.provider.RequestCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.provider.RequestCooldownManager.process

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives, Platform and System Integration

### messenger.proto.bw_chat2.provider.RequestCooldownManager.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.provider.RequestCooldownManager.validate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.RequestCooldownManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives, Security and Validation

### messenger.proto.bw_chat2.provider.ResponseDictHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "clear", 
    "excludeRqsByValue", 
    "popRq", 
    "pushRq"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseHandler"
  ]
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseDictHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseDictHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseDictHandler.excludeRqsByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseDictHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseDictHandler.popRq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reqID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseDictHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseDictHandler.pushRq

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseDictHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onResponseFailure", 
    "_onResponseSuccess", 
    "popRq", 
    "pushRq", 
    "registerHandlers", 
    "unregisterHandlers"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ActionsHandler"
  ]
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseHandler._onResponseFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseHandler._onResponseSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseHandler.popRq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reqID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseHandler.pushRq

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseHandler.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseHandler.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseSeqHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "clear", 
    "popRq", 
    "pushRq"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseHandler"
  ]
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseSeqHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseSeqHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseSeqHandler.popRq

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reqID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseSeqHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.ResponseSeqHandler.pushRq

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.ResponseSeqHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.provider.SequenceIDGenerator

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

### messenger.proto.bw_chat2.provider.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.provider.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.provider.SequenceIDGenerator"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider._ACTIONS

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

### messenger.proto.bw_chat2.provider._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.provider._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.provider._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.bw_chat2.provider._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider._ACTIONS"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider._ChatCooldownManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getDefaultCoolDown", 
    "lookupName"
  ], 
  "bases": [
    "gui.shared.rq_cooldown.RequestCooldownManager"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider._ChatCooldownManager.getDefaultCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider._ChatCooldownManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider._ChatCooldownManager.lookupName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rqTypeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider._ChatCooldownManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.addCoolDowns

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currTime, listOfCoolDownTimeData, cmdID, cmdName, cmdCooldownTime, cmdTargetID, reqID, cooldownConf)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.areSenderCooldownsActive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currTime, listOfCoolDownTimeData, cmdIDToSend, targetIDToSend)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.createCoolDownError

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.defaultdict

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

### messenger.proto.bw_chat2.provider.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.defaultdict"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.deque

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

### messenger.proto.bw_chat2.provider.deque.append

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the right side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.deque.appendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Add an element to the left side of the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.deque.clear

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove all elements from the deque.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.deque.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.count(value) -> integer -- return number of occurrences of value

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.deque.extend

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the right side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.deque.extendleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Extend the left side of the deque with elements from the iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.deque.pop

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the rightmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.deque.popleft

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Remove and return the leftmost element.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.deque.remove

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.remove(value) -- remove first occurrence of value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.deque.reverse

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.reverse() -- reverse *IN PLACE*

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.deque.rotate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Rotate the deque n steps to the right (default n=1).  If n is negative, rotates left.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.provider.deque"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.messageArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.provider.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, User Interface

## Relationships

- messenger.proto.bw_chat2.provider.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.defaultdict - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.defaultdict.copy (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.deque - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.deque - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.deque.extend (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.deque - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.deque.appendleft (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.deque - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.deque.popleft (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.deque - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.deque.pop (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.deque - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.deque.remove (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.deque - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.deque.append (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.deque - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.deque.reverse (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.deque - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.deque.count (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.deque - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.deque.rotate (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.deque - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.deque.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.deque - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.deque.extendleft (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.getActionCooldownData (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.unregisterHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.setBattleActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.filterOutMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.setActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.onActionReceived (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__addActionToQueue (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__sendAction (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.registerHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__shouldShowErrorMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.filterInMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.doAction (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__getCooldownTime (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.setEnable (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.clearBattleActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.isActionInCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.clearActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.setFilters (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__sendActionsFromQueue (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider._BWChatProvider__isCooldownInProcess (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.BWChatProvider.goToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ChatCooldownManager - **INHERITS** -> gui.shared.rq_cooldown.RequestCooldownManager (Runtime class __bases__)
- messenger.proto.bw_chat2.provider._ChatCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider._ChatCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ChatCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider._ChatCooldownManager.lookupName (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager.reset (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager._showSysMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager.getDefaultCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager.isInProcess (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager.getTime (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager.validate (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager.lookupName (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager.getCoolDownMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager.getCommonCooldown (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager.adjust (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager.process (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager.fireEvent (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.RequestCooldownManager - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.RequestCooldownManager._RequestCooldownManager__getCommonCooldownTimeLeft (Runtime class dictionary)
- messenger.proto.bw_chat2.provider - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- messenger.proto.bw_chat2.provider.ResponseHandler - **INHERITS** -> messenger.proto.bw_chat2.provider.ActionsHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.ResponseHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseHandler.pushRq (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseHandler._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseHandler._onResponseSuccess (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseHandler.popRq (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ActionsHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.ActionsHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ActionsHandler.unregisterHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ActionsHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ActionsHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ActionsHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ActionsHandler.provider (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ActionsHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ActionsHandler.registerHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.SequenceIDGenerator - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.provider.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- messenger.proto.bw_chat2.provider.SequenceIDGenerator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.SequenceIDGenerator.max (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.SequenceIDGenerator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.SequenceIDGenerator.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.SequenceIDGenerator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.SequenceIDGenerator.next (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.SequenceIDGenerator - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.provider.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- messenger.proto.bw_chat2.provider.CallbackDataNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider._ACTIONS.getActionName (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider._ACTIONS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.bw_chat2.provider._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider._ACTIONS.isBattleChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.provider - **IMPORTS** -> gui.shared.utils.transport (Runtime module namespace reference)
- messenger.proto.bw_chat2.provider.ResponseSeqHandler - **INHERITS** -> messenger.proto.bw_chat2.provider.ResponseHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.ResponseSeqHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseSeqHandler.pushRq (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseSeqHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseSeqHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseSeqHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseSeqHandler.popRq (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ChatProviderReplayHelper._ChatProviderReplayHelper__isActionWrittenToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ChatProviderReplayHelper._ChatProviderReplayHelper__onActionReceivedFromReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ChatProviderReplayHelper.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ChatProviderReplayHelper.onActionReceived (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ChatProviderReplayHelper._ChatProviderReplayHelper__storeUnitChatActions (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ChatProviderReplayHelper - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ChatProviderReplayHelper.goToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.REQUEST_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.provider - **IMPORTS** -> weakref (Runtime module namespace reference)
- messenger.proto.bw_chat2.provider.ResponseDictHandler - **INHERITS** -> messenger.proto.bw_chat2.provider.ResponseHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.provider.ResponseDictHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseDictHandler.pushRq (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseDictHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseDictHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseDictHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseDictHandler.popRq (Runtime class dictionary)
- messenger.proto.bw_chat2.provider.ResponseDictHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.provider.ResponseDictHandler.excludeRqsByValue (Runtime class dictionary)
- messenger.proto.bw_chat2.provider - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- messenger.proto.bw_chat2.provider - **IMPORTS** -> Event (Runtime module namespace reference)