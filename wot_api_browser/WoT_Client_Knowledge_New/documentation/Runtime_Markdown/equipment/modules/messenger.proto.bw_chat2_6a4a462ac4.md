# messenger.proto.bw_chat2

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw_chat2
- **Objects:** 95
- **Updated:** 2026-12-02 11:21:55

## Objects

### messenger.proto.bw_chat2

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BWChatProvider", 
    "BWProtoPlugin", 
    "BWServerSettings", 
    "IProtoPlugin", 
    "MESSENGER_SCOPE", 
    "PROTO_TYPE", 
    "UsersHandler", 
    "VOIPChatController", 
    "VOIPChatProvider", 
    "absolute_import", 
    "admin_chat_cmd", 
    "battle_chat_cmd", 
    "chat_handlers", 
    "entities", 
    "errors", 
    "find_criteria", 
    "g_messengerEvents", 
    "g_settings", 
    "limits", 
    "provider", 
    "search_processor", 
    "unit_chat_cmd", 
    "wrappers"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider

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

### messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__addActionToQueue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__getCooldownTime

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__isCooldownInProcess

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Platform and System Integration

### messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__sendAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__sendActionsFromQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__shouldShowErrorMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider.clearActionCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider.clearBattleActionCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestID, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.BWChatProvider.doAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider.filterInMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider.filterOutMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text, limits)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider.getActionCooldownData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Replays and Battle Recording

### messenger.proto.bw_chat2.BWChatProvider.isActionInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider.onActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider.registerHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.BWChatProvider.setActionCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, coolDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider.setBattleActionCoolDown

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.BWChatProvider.setEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWChatProvider.unregisterHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWChatProvider"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.BWProtoPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_BWProtoPlugin__adminChat", 
    "_BWProtoPlugin__arenaChat", 
    "_BWProtoPlugin__battleCmd", 
    "_BWProtoPlugin__isConnected", 
    "_BWProtoPlugin__provider", 
    "_BWProtoPlugin__unitChat", 
    "_BWProtoPlugin__users", 
    "_BWProtoPlugin__voipCtrl", 
    "_BWProtoPlugin__voipProvider", 
    "adminChat", 
    "arenaChat", 
    "battleCmd", 
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "onActionReceived", 
    "provider", 
    "setFilters", 
    "unitChat", 
    "users", 
    "view", 
    "voipController", 
    "voipProvider"
  ], 
  "bases": [
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWProtoPlugin.adminChat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWProtoPlugin.arenaChat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.BWProtoPlugin.battleCmd

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.proto.bw_chat2.BWProtoPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWProtoPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWProtoPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWProtoPlugin.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication, Replays and Battle Recording

### messenger.proto.bw_chat2.BWProtoPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWProtoPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWProtoPlugin.onActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, reqID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWProtoPlugin.provider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWProtoPlugin.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWProtoPlugin.unitChat

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWProtoPlugin.users

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.BWProtoPlugin.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication, User Interface

### messenger.proto.bw_chat2.BWProtoPlugin.voipController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.BWProtoPlugin.voipProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.IProtoPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "clear", 
    "connect", 
    "disconnect", 
    "goToReplay", 
    "init", 
    "isConnected", 
    "setFilters", 
    "view"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.IProtoPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.IProtoPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.IProtoPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.IProtoPlugin.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication, Replays and Battle Recording

### messenger.proto.bw_chat2.IProtoPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.IProtoPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.IProtoPlugin.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.IProtoPlugin.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication, User Interface

### messenger.proto.bw_chat2.MESSENGER_SCOPE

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

### messenger.proto.bw_chat2.PROTO_TYPE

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

### messenger.proto.bw_chat2.UsersHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_onResponseFailure", 
    "_onResponseSuccess", 
    "clear", 
    "findUsers", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.bw_chat2.provider.ResponseDictHandler"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler._onResponseFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler._onResponseSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.UsersHandler.findUsers

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.UsersHandler"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.VOIPChatController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_VOIPChatController__applyUserSettings", 
    "_VOIPChatController__callbacks", 
    "_VOIPChatController__captureDevicesCallbacks", 
    "_VOIPChatController__captureDevicesResponse", 
    "_VOIPChatController__failedResponse", 
    "_VOIPChatController__initResponse", 
    "_VOIPChatController__initialize", 
    "_VOIPChatController__initializeSettings", 
    "_VOIPChatController__onCaptureDeviceSet", 
    "_VOIPChatController__onJoinedChannel", 
    "_VOIPChatController__onLeftChannel", 
    "_VOIPChatController__onPlayerSpeaking", 
    "_VOIPChatController__onToggleChannelEnabled", 
    "_VOIPChatController__showMessage", 
    "enableCurrentChannel", 
    "invalidateInitialization", 
    "invalidateMicrophoneMute", 
    "isCurrentChannelEnabled", 
    "isPlayerSpeaking", 
    "isReady", 
    "isVOIPEnabled", 
    "isVivox", 
    "requestCaptureDevices", 
    "setMicrophoneMute", 
    "settingsCore", 
    "start", 
    "stop"
  ], 
  "bases": [
    "messenger.proto.interfaces.IVOIPChatController"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__applyUserSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__captureDevicesResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__failedResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__initResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__initializeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Resources and Configuration, XML and Game Configuration

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onCaptureDeviceSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deviceName, success)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onJoinedChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, isTestChannel, isRejoin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onLeftChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel, wasTestChannel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID, isSpeak)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onToggleChannelEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__showMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (enable, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController.enableCurrentChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController.invalidateInitialization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Security and Validation

### messenger.proto.bw_chat2.VOIPChatController.invalidateMicrophoneMute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Security and Validation

### messenger.proto.bw_chat2.VOIPChatController.isCurrentChannelEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController.isPlayerSpeaking

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, accountDBID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController.isReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController.isVivox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController.requestCaptureDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Entities and Components, Missions and Objectives

### messenger.proto.bw_chat2.VOIPChatController.setMicrophoneMute

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatController"
}

**Additional Topics:** Social Features and Communication, Entities and Components

### messenger.proto.bw_chat2.VOIPChatProvider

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

### messenger.proto.bw_chat2.VOIPChatProvider._VOIPChatProvider__onChannelAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider._VOIPChatProvider__onChannelLost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider._onResponseFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.bw_chat2.VOIPChatProvider._onResponseSuccess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ids, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.proto.bw_chat2.VOIPChatProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.getChannelParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.leave

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.logVivoxLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw_chat2.VOIPChatProvider.registerHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw_chat2.VOIPChatProvider.requestCredentials

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw_chat2.VOIPChatProvider.unregisterHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.VOIPChatProvider"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

## Relationships

- messenger.proto.bw_chat2 - **IMPORTS** -> messenger.proto.bw_chat2.wrappers (Runtime module namespace reference)
- messenger.proto.bw_chat2.BWChatProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.getActionCooldownData (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.unregisterHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.setBattleActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.filterOutMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.setActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.onActionReceived (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__addActionToQueue (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__sendAction (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.registerHandler (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__shouldShowErrorMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.filterInMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.doAction (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__getCooldownTime (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.setEnable (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.clearBattleActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.isActionInCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.clearActionCoolDown (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.setFilters (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__sendActionsFromQueue (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider._BWChatProvider__isCooldownInProcess (Runtime class dictionary)
- messenger.proto.bw_chat2.BWChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWChatProvider.goToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2 - **IMPORTS** -> messenger.proto.bw_chat2.chat_handlers (Runtime module namespace reference)
- messenger.proto.bw_chat2 - **IMPORTS** -> messenger.proto.bw_chat2.battle_chat_cmd (Runtime module namespace reference)
- messenger.proto.bw_chat2.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2 - **IMPORTS** -> messenger.proto.bw_chat2.find_criteria (Runtime module namespace reference)
- messenger.proto.bw_chat2 - **IMPORTS** -> messenger.proto.bw_chat2.search_processor (Runtime module namespace reference)
- messenger.proto.bw_chat2 - **IMPORTS** -> messenger.proto.bw_chat2.admin_chat_cmd (Runtime module namespace reference)
- messenger.proto.bw_chat2 - **IMPORTS** -> messenger.proto.bw_chat2.BWServerSettings (Runtime module namespace reference)
- messenger.proto.bw_chat2.BWProtoPlugin - **INHERITS** -> messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.BWProtoPlugin.users (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWProtoPlugin.onActionReceived (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.BWProtoPlugin.arenaChat (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.BWProtoPlugin.voipController (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.BWProtoPlugin.voipProvider (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.BWProtoPlugin.unitChat (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.BWProtoPlugin.adminChat (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.BWProtoPlugin.battleCmd (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWProtoPlugin.init (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.BWProtoPlugin.provider (Runtime property descriptor)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.BWProtoPlugin.view (Runtime class dictionary)
- messenger.proto.bw_chat2 - **IMPORTS** -> messenger.proto.bw_chat2.errors (Runtime module namespace reference)
- messenger.proto.bw_chat2 - **IMPORTS** -> messenger.proto.bw_chat2.limits (Runtime module namespace reference)
- messenger.proto.bw_chat2.IProtoPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.IProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.IProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.IProtoPlugin.init (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.IProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.IProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.IProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.IProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.bw_chat2.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw_chat2.IProtoPlugin.view (Runtime class dictionary)
- messenger.proto.bw_chat2.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2 - **IMPORTS** -> messenger.proto.bw_chat2.entities (Runtime module namespace reference)
- messenger.proto.bw_chat2 - **IMPORTS** -> messenger.proto.bw_chat2.provider (Runtime module namespace reference)
- messenger.proto.bw_chat2.UsersHandler - **INHERITS** -> messenger.proto.bw_chat2.provider.ResponseDictHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.UsersHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.findUsers (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.UsersHandler - **DECLARES_METHOD** -> messenger.proto.bw_chat2.UsersHandler._onResponseSuccess (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **INHERITS** -> messenger.proto.interfaces.IVOIPChatController (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onLeftChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onCaptureDeviceSet (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.isReady (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__showMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.isVivox (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.setMicrophoneMute (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__failedResponse (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.invalidateInitialization (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.stop (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onToggleChannelEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onPlayerSpeaking (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.isPlayerSpeaking (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__onJoinedChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.isCurrentChannelEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.isVOIPEnabled (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.enableCurrentChannel (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__initializeSettings (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__captureDevicesResponse (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__initialize (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.start (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__initResponse (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.requestCaptureDevices (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController.invalidateMicrophoneMute (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatController - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatController._VOIPChatController__applyUserSettings (Runtime class dictionary)
- messenger.proto.bw_chat2 - **IMPORTS** -> messenger.proto.bw_chat2.unit_chat_cmd (Runtime module namespace reference)
- messenger.proto.bw_chat2.VOIPChatProvider - **INHERITS** -> messenger.proto.bw_chat2.provider.ResponseDictHandler (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatProvider - **INHERITS** -> messenger.proto.interfaces.IVOIPChatProvider (Runtime class __bases__)
- messenger.proto.bw_chat2.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.leave (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.requestCredentials (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider._onResponseFailure (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider._onResponseSuccess (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.clear (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider._VOIPChatProvider__onChannelLost (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider._VOIPChatProvider__onChannelAvailable (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.logVivoxLogin (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.unregisterHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.registerHandlers (Runtime class dictionary)
- messenger.proto.bw_chat2.VOIPChatProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.VOIPChatProvider.getChannelParams (Runtime class dictionary)