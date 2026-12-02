# messenger.proto.bw

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.proto.bw
- **Objects:** 125
- **Updated:** 2026-12-02 11:21:54

## Objects

### messenger.proto.bw

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BWProtoPlugin", 
    "BWServerSettings", 
    "CHAT_RESPONSES", 
    "ChannelsManager", 
    "ChatActionsListener", 
    "ClanListener", 
    "IProtoPlugin", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "PROTO_TYPE", 
    "ServiceChannelManager", 
    "UsersManager", 
    "absolute_import", 
    "bw_chat_string_utils", 
    "cooldown", 
    "entities", 
    "errors", 
    "find_criteria", 
    "g_messengerEvents", 
    "g_settings", 
    "limits", 
    "search_processors", 
    "wrappers"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_BWProtoPlugin__defaultErrorHandler", 
    "_BWProtoPlugin__errorsHandlers", 
    "_BWProtoPlugin__getClanListener", 
    "_BWProtoPlugin__isConnected", 
    "_BWProtoPlugin__onActionFailure", 
    "_BWProtoPlugin__onChatBanned", 
    "_BWProtoPlugin__onCommandInCooldown", 
    "_BWProtoPlugin__onMemberBanned", 
    "_BWProtoPlugin__passError", 
    "_addChatActionsListeners", 
    "_removeChatActionsListeners", 
    "channels", 
    "clanListener", 
    "clear", 
    "connect", 
    "disconnect", 
    "isConnected", 
    "onChatActionFailure", 
    "serviceChannel", 
    "setFilters", 
    "users", 
    "view"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener", 
    "messenger.proto.interfaces.IProtoPlugin"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__getClanListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onActionFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onChatBanned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onCommandInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onMemberBanned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__passError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin._addChatActionsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.BWProtoPlugin._removeChatActionsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.BWProtoPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin.onChatActionFailure

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.BWProtoPlugin.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.BWProtoPlugin"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.bw.ChannelsManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_ChannelsManager__makeMemberFromDict", 
    "_ChannelsManager__me_onUsersListReceived", 
    "_ChannelsManager__ms_onUserPreferencesUpdated", 
    "_ChannelsManager__onBroadcast", 
    "_ChannelsManager__onChannelDestroyed", 
    "_ChannelsManager__onChannelInfoUpdated", 
    "_ChannelsManager__onChannelNotExists", 
    "_ChannelsManager__onChatChannelCreated", 
    "_ChannelsManager__onCommandInCooldown", 
    "_ChannelsManager__onEnterChat", 
    "_ChannelsManager__onLeaveChat", 
    "_ChannelsManager__onMemberStatusUpdate", 
    "_ChannelsManager__onReceiveMembersDelta", 
    "_ChannelsManager__onRequestChannelMembers", 
    "_ChannelsManager__onRequestChannels", 
    "_ChannelsManager__onSelfEnterChat", 
    "_ChannelsManager__onSelfLeaveChat", 
    "_ChannelsManager__removeBattleChannels", 
    "addListeners", 
    "channelsStorage", 
    "clear", 
    "createChannel", 
    "exitFromChannel", 
    "exitFromLazyChannels", 
    "findChannels", 
    "joinToChannel", 
    "removeAllListeners", 
    "removeChannelFromClient", 
    "requestChannelMembers", 
    "sendCommand", 
    "sendMessage", 
    "setFiltersChain", 
    "switch", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__makeMemberFromDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, memberData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__me_onUsersListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__ms_onUserPreferencesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onBroadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onChannelDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Damage and Destruction, Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onChannelInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onChannelNotExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onChatChannelCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onCommandInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionResponse, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onEnterChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onLeaveChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onMemberStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onReceiveMembersDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onRequestChannelMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onRequestChannels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onSelfEnterChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__onSelfLeaveChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager._ChannelsManager__removeBattleChannels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.proto.bw.ChannelsManager.addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.ChannelsManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.createChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.exitFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.exitFromLazyChannels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.findChannels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.joinToChannel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.removeAllListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.ChannelsManager.removeChannelFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ChannelsManager.requestChannelMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### messenger.proto.bw.ChannelsManager.sendCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID, command, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channelID, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.setFiltersChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChannelsManager.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChannelsManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ChatActionsListener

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

### messenger.proto.bw.ChatActionsListener.addListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ChatActionsListener.handleChatActionFailureEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionResponse, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChatActionsListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.ChatActionsListener.removeAllListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ChatActionsListener.removeListener

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ChatActionsListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.ClanListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_ClanListener__ce_onChannelDestroyed", 
    "_ClanListener__ce_onChannelInited", 
    "_ClanListener__ce_onMembersListChanged", 
    "_ClanListener__clearClanChannel", 
    "_ClanListener__findClanChannel", 
    "_ClanListener__initClanChannel", 
    "_ClanListener__pc_onClanInfoChanged", 
    "_ClanListener__pe_onClanMembersListChanged", 
    "_ClanListener__refreshClanMembers", 
    "channelsStorage", 
    "playerCtx", 
    "start", 
    "stop", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener._ClanListener__ce_onChannelDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener"
}

**Additional Topics:** Clans and Team Play, Damage and Destruction, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener._ClanListener__ce_onChannelInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener._ClanListener__ce_onMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener._ClanListener__clearClanChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener._ClanListener__findClanChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener._ClanListener__initClanChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener._ClanListener__pc_onClanInfoChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener._ClanListener__pe_onClanMembersListChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener._ClanListener__refreshClanMembers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.bw.ClanListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ClanListener"
}

**Additional Topics:** Clans and Team Play, Events and Handlers, Social Features and Communication

### messenger.proto.bw.IProtoPlugin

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

### messenger.proto.bw.IProtoPlugin.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.IProtoPlugin.connect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.IProtoPlugin.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.IProtoPlugin.goToReplay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.IProtoPlugin"
}

**Additional Topics:** Replays and Battle Recording, Social Features and Communication

### messenger.proto.bw.IProtoPlugin.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.IProtoPlugin.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.IProtoPlugin.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgFilterChain)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.IProtoPlugin"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.IProtoPlugin.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.IProtoPlugin"
}

**Additional Topics:** User Interface, Social Features and Communication

### messenger.proto.bw.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### messenger.proto.bw.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.PROTO_TYPE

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

### messenger.proto.bw.ServiceChannelManager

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

### messenger.proto.bw.ServiceChannelManager._ServiceChannelManager__addClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager._ServiceChannelManager__addServerMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager._handleUnreadMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isServerMsg, clientID, formatted, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.getReadMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.getUnreadCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.handleUnreadMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.onReceivePersonalSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.onReceiveSysMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.pushClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.pushClientSysMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.requestLastServiceMessages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.resetUnreadCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.ServiceChannelManager.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.ServiceChannelManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "_UsersManager__addContactsListeners", 
    "_UsersManager__ce_onConnectStateChanged", 
    "_UsersManager__onAddFriend", 
    "_UsersManager__onAddIgnored", 
    "_UsersManager__onCommandInCooldown", 
    "_UsersManager__onFriendStatusUpdate", 
    "_UsersManager__onIncorrectCharacter", 
    "_UsersManager__onRemoveFriend", 
    "_UsersManager__onRemoveIgnored", 
    "_UsersManager__onRosterReceived", 
    "_UsersManager__onSetMuted", 
    "_UsersManager__onUnsetMuted", 
    "_UsersManager__onUserRosterChange", 
    "_UsersManager__onUserRosterRemoved", 
    "addFriend", 
    "addIgnored", 
    "addListeners", 
    "clear", 
    "createPrivateChannel", 
    "removeAllListeners", 
    "removeFriend", 
    "removeIgnored", 
    "requestFriendStatus", 
    "requestUsersRoster", 
    "setMuted", 
    "switch", 
    "unsetMuted", 
    "usersStorage", 
    "view"
  ], 
  "bases": [
    "messenger.proto.bw.ChatActionsListener.ChatActionsListener"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__addContactsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication, Events and Handlers

### messenger.proto.bw.UsersManager._UsersManager__ce_onConnectStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__onAddFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__onAddIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__onCommandInCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionResponse, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__onFriendStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__onIncorrectCharacter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionResponse, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__onRemoveFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__onRemoveIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__onRosterReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__onSetMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__onUnsetMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__onUserRosterChange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.bw.UsersManager._UsersManager__onUserRosterRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chatAction, actionID, exclude)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### messenger.proto.bw.UsersManager.addFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.addIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.UsersManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.createPrivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, friendID, friendName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.removeAllListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### messenger.proto.bw.UsersManager.removeFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.removeIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.requestFriendStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Missions and Objectives

### messenger.proto.bw.UsersManager.requestUsersRoster

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Client-Server Communication, Matchmaker and Matchmaking, Missions and Objectives, Social Features and Communication

### messenger.proto.bw.UsersManager.setMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.unsetMuted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** Social Features and Communication

### messenger.proto.bw.UsersManager.view

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw.UsersManager"
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- messenger.proto.bw.ChatActionsListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ChatActionsListener.addListener (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ChatActionsListener.handleChatActionFailureEvent (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ChatActionsListener.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.ChatActionsListener - **DECLARES_METHOD** -> messenger.proto.bw.ChatActionsListener.removeListener (Runtime class dictionary)
- messenger.proto.bw - **IMPORTS** -> messenger.proto.bw.wrappers (Runtime module namespace reference)
- messenger.proto.bw - **IMPORTS** -> messenger.proto.bw.cooldown (Runtime module namespace reference)
- messenger.proto.bw - **IMPORTS** -> messenger.proto.bw.find_criteria (Runtime module namespace reference)
- messenger.proto.bw.UsersManager - **INHERITS** -> messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__onRosterReceived (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.setMuted (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__onSetMuted (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.removeFriend (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__onCommandInCooldown (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__onUserRosterRemoved (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__ce_onConnectStateChanged (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__onUserRosterChange (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.createPrivateChannel (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__onRemoveFriend (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.addListeners (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__addContactsListeners (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.removeIgnored (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.addFriend (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__onFriendStatusUpdate (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__onUnsetMuted (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.clear (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.addIgnored (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__onAddIgnored (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.unsetMuted (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__onAddFriend (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.switch (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__onRemoveIgnored (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.requestUsersRoster (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.requestFriendStatus (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager._UsersManager__onIncorrectCharacter (Runtime class dictionary)
- messenger.proto.bw.UsersManager - **DECLARES_METHOD** -> messenger.proto.bw.UsersManager.view (Runtime class dictionary)
- messenger.proto.bw.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager - **INHERITS** -> messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.pushClientSysMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.handleUnreadMessages (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.requestLastServiceMessages (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.onReceivePersonalSysMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.resetUnreadCount (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.getReadMessages (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.pushClientMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager._ServiceChannelManager__addServerMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.addListeners (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.onReceiveSysMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.getUnreadCount (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.clear (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.switch (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager.getMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager._handleUnreadMessage (Runtime class dictionary)
- messenger.proto.bw.ServiceChannelManager - **DECLARES_METHOD** -> messenger.proto.bw.ServiceChannelManager._ServiceChannelManager__addClientMessage (Runtime class dictionary)
- messenger.proto.bw - **IMPORTS** -> messenger.proto.bw.BWServerSettings (Runtime module namespace reference)
- messenger.proto.bw.BWProtoPlugin - **INHERITS** -> messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw.BWProtoPlugin - **INHERITS** -> messenger.proto.interfaces.IProtoPlugin (Runtime class __bases__)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onMemberBanned (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__getClanListener (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onChatBanned (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin._removeChatActionsListeners (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin.onChatActionFailure (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__passError (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin._addChatActionsListeners (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onActionFailure (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin._BWProtoPlugin__onCommandInCooldown (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.bw.BWProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.BWProtoPlugin.view (Runtime class dictionary)
- messenger.proto.bw - **IMPORTS** -> messenger.proto.bw.errors (Runtime module namespace reference)
- messenger.proto.bw - **IMPORTS** -> messenger.proto.bw.limits (Runtime module namespace reference)
- messenger.proto.bw.IProtoPlugin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.IProtoPlugin.disconnect (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.IProtoPlugin.clear (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.IProtoPlugin.init (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.IProtoPlugin.isConnected (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.IProtoPlugin.connect (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.IProtoPlugin.setFilters (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.IProtoPlugin.goToReplay (Runtime class dictionary)
- messenger.proto.bw.IProtoPlugin - **DECLARES_METHOD** -> messenger.proto.bw.IProtoPlugin.view (Runtime class dictionary)
- messenger.proto.bw - **IMPORTS** -> messenger.proto.bw.search_processors (Runtime module namespace reference)
- messenger.proto.bw - **IMPORTS** -> messenger.proto.bw.entities (Runtime module namespace reference)
- messenger.proto.bw.ChannelsManager - **INHERITS** -> messenger.proto.bw.ChatActionsListener.ChatActionsListener (Runtime class __bases__)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.removeAllListeners (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.exitFromChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.exitFromLazyChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onRequestChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onLeaveChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.setFiltersChain (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onChannelInfoUpdated (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onChatChannelCreated (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onBroadcast (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__makeMemberFromDict (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onMemberStatusUpdate (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onSelfLeaveChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onEnterChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__me_onUsersListReceived (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onRequestChannelMembers (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onChannelNotExists (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.sendCommand (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__removeBattleChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onChannelDestroyed (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onCommandInCooldown (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.findChannels (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.joinToChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onReceiveMembersDelta (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.removeChannelFromClient (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.requestChannelMembers (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.addListeners (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__ms_onUserPreferencesUpdated (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager._ChannelsManager__onSelfEnterChat (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.clear (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.createChannel (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.switch (Runtime class dictionary)
- messenger.proto.bw.ChannelsManager - **DECLARES_METHOD** -> messenger.proto.bw.ChannelsManager.sendMessage (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener._ClanListener__initClanChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.stop (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener._ClanListener__pc_onClanInfoChanged (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener._ClanListener__clearClanChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener._ClanListener__ce_onMembersListChanged (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener._ClanListener__ce_onChannelDestroyed (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener._ClanListener__findClanChannel (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener._ClanListener__refreshClanMembers (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener.start (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener._ClanListener__ce_onChannelInited (Runtime class dictionary)
- messenger.proto.bw.ClanListener - **DECLARES_METHOD** -> messenger.proto.bw.ClanListener._ClanListener__pe_onClanMembersListChanged (Runtime class dictionary)
- messenger.proto.bw - **IMPORTS** -> messenger.proto.bw.bw_chat_string_utils (Runtime module namespace reference)