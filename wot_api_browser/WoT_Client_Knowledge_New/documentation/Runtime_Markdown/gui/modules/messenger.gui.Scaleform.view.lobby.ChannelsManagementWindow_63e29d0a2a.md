# messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow
- **Objects:** 76
- **Updated:** 2026-12-02 11:21:51

## Objects

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/view/lobby/ChannelsManagementWindow.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ChannelsManagementWindow", 
    "ChannelsManagementWindowMeta", 
    "DATA_TYPE", 
    "IS_CHINA", 
    "ISearchHandler", 
    "LOG_ERROR", 
    "LobbyEntry", 
    "MESSENGER", 
    "MESSENGER_SCOPE", 
    "MessengerEntry", 
    "PROTO_TYPE", 
    "SearchChannelsDataProvider", 
    "TARGET_ID", 
    "absolute_import", 
    "g_messengerEvents", 
    "g_windowsStoredData", 
    "i18n", 
    "proto_getter", 
    "stored_window"
  ]
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_ChannelsManagementWindow__setInitialGeometry", 
    "_dispose", 
    "_populate", 
    "createChannel", 
    "getSearchLimitLabel", 
    "joinToChannel", 
    "onSearchComplete", 
    "onSearchFailed", 
    "onWindowClose", 
    "proto", 
    "searchToken"
  ], 
  "bases": [
    "messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta", 
    "messenger.proto.interfaces.ISearchHandler"
  ]
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow._ChannelsManagementWindow__setInitialGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (window, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (window, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.createChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, usePassword, password, retype)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.getSearchLimitLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.joinToChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.onSearchComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.onSearchFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.searchToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "as_freezSearchButtonS", 
    "as_getDataProviderS", 
    "as_hideChannelNameInputS", 
    "createChannel", 
    "getSearchLimitLabel", 
    "joinToChannel", 
    "searchToken"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView"
  ]
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.as_freezSearchButtonS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.as_getDataProviderS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.as_hideChannelNameInputS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isHide)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.createChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, usePassword, password, retype)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.getSearchLimitLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.joinToChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.searchToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.DATA_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CAROUSEL_WINDOW", 
    "CHANNEL_WINDOW", 
    "RANGE", 
    "UNIQUE_WINDOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "onExcludeFromSearch", 
    "onSearchComplete", 
    "onSearchFailed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler.onExcludeFromSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler.onSearchComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler.onSearchFailed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_LobbyEntry__handleLazyChannelCtlDestroyed", 
    "_LobbyEntry__handleLazyChannelCtlInited", 
    "_LobbyEntry__handleLobbyChannelCtlDestroyed", 
    "_LobbyEntry__handleLobbyChannelCtlInited", 
    "_LobbyEntry__handlePrbChannelControllerInited", 
    "_LobbyEntry__handleRqActivateChannel", 
    "_LobbyEntry__handleRqDeactivateChannel", 
    "_LobbyEntry__handleRqExitFromChannel", 
    "_LobbyEntry__me_onChannelInfoUpdated", 
    "_LobbyEntry__me_onCommandReceived", 
    "_LobbyEntry__me_onConnectingToSecureChannel", 
    "_LobbyEntry__me_onErrorReceived", 
    "_LobbyEntry__me_onHistoryReceived", 
    "_LobbyEntry__me_onMessageReceived", 
    "_LobbyEntry__me_onPlayerEnterChannelByAction", 
    "_LobbyEntry__me_onUserActionReceived", 
    "_LobbyEntry__setView4Ctrl", 
    "addClientMessage", 
    "carouselHandler", 
    "channelsCtrl", 
    "channelsStorage", 
    "clear", 
    "close", 
    "init", 
    "show"
  ], 
  "bases": [
    "messenger.gui.interfaces.IGUIEntry"
  ]
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleLazyChannelCtlDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleLazyChannelCtlInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleLobbyChannelCtlDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleLobbyChannelCtlInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handlePrbChannelControllerInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleRqActivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleRqDeactivateChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleRqExitFromChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onChannelInfoUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onConnectingToSecureChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onErrorReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, error)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onHistoryReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onMessageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onPlayerEnterChannelByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, channel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__setView4Ctrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.addClientMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.carouselHandler

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.channelsCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextScope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1328, 
  "attribute_names": [
    "BATTLE_HISTORY_DOWNMESSAGE", 
    "BATTLE_HISTORY_HEADER", 
    "BATTLE_HISTORY_LATESTMESSAGE", 
    "BATTLE_HISTORY_TITLE", 
    "BATTLE_HISTORY_UPMESSAGE", 
    "BATTLE_RECEIVERS_CHATISLOCKED", 
    "BATTLE_RECEIVERS_CHATISLOCKEDCOUNTRYCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDOTHERCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDPARENTALCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDTOOLTIP", 
    "BATTLE_RECEIVERS_COMMON", 
    "BATTLE_RECEIVERS_SQUAD", 
    "BATTLE_RECEIVERS_TEAM", 
    "BATTLE_TOOLTIPS_CANCEL", 
    "BATTLE_TOOLTIPS_CHANGERECEIVER", 
    "BATTLE_TOOLTIPS_DEFAULT", 
    "BATTLE_TOOLTIPS_DURINGCHAT", 
    "BATTLE_TOOLTIPS_MUTEPLAYER", 
    "BATTLE_TOOLTIPS_SEND", 
    "BATTLE_TOOLTIPS_STARTCHAT", 
    "BATTLE_TOOLTIPS_TOXICMESSAGE", 
    "BATTLE_TOOLTIPS_USINGCHAT", 
    "BATTLE_TOOLTIPS_WITHSQUAD", 
    "BATTLE_UNKNOWN_ALLY", 
    "BATTLE_UNKNOWN_ENEMY", 
    "CHAT_ACTION_BROADCAST_BATTLE_MESSAGE", 
    "CHAT_ACTION_BROADCAST_UNIT_MESSAGE", 
    "CHAT_ACTION_ENUM", 
    "CHAT_ACTION_FIND_USERS_BY_NAME", 
    "CHAT_ACTION_GET_VOIP_CREDENTIALS", 
    "CHAT_ERROR_CANNOT_BAN_ONESELF", 
    "CHAT_ERROR_ENUM", 
    "CHAT_ERROR_GENERIC_ERROR", 
    "CHAT_ERROR_IS_BUSY", 
    "CHAT_ERROR_NOT_ALLOWED", 
    "CHAT_ERROR_NOT_READY", 
    "CHAT_ERROR_USER_NOT_FOUND", 
    "CHAT_ERROR_WRONG_ARGS", 
    "CHAT_KOREAMESSAGE_CURFEW", 
    "CHAT_KOREAMESSAGE_DAILYLIMIT", 
    "CHAT_KOREAMESSAGE_WEEKLYLIMIT", 
    "CHAT_PARENTCONTROLMESSAGE_TIMELIMIT", 
    "CHAT_PERSONALMESSAGE_WARNINGBODY", 
    "CHAT_PERSONALMESSAGE_WARNINGHEAD", 
    "CHAT_POSTBATTLESHARING_LABEL", 
    "CHAT_TOXICMESSAGES_BLOCKEDMESSAGE", 
    "CLIENT_ACTION_ADD_FRIEND", 
    "CLIENT_ACTION_ADD_GROUP", 
    "CLIENT_ACTION_ADD_IGNORED", 
    "CLIENT_ACTION_APPROVE_FRIENDSHIP", 
    "CLIENT_ACTION_CANCEL_FRIENDSHIP", 
    "CLIENT_ACTION_CHANGE_GROUP", 
    "CLIENT_ACTION_CREATE_USER_ROOM", 
    "CLIENT_ACTION_ENUM", 
    "CLIENT_ACTION_FIND_USERS_BY_PREFIX", 
    "CLIENT_ACTION_JOIN_USER_ROOM", 
    "CLIENT_ACTION_LEAVE_USER_ROOM", 
    "CLIENT_ACTION_REMOVE_FRIEND", 
    "CLIENT_ACTION_REMOVE_IGNORED", 
    "CLIENT_ACTION_REMOVE_NOTE", 
    "CLIENT_ACTION_RQ_FRIENDSHIP", 
    "CLIENT_ACTION_RQ_HISTORY", 
    "CLIENT_ACTION_SEARCH_USER_ROOM", 
    "CLIENT_ACTION_SEND_MESSAGE", 
    "CLIENT_ACTION_SET_MUTE", 
    "CLIENT_ACTION_SET_NOTE", 
    "CLIENT_ACTION_UNSET_MUTE", 
    "CLIENT_BATTLE_ROYALE_SQUAD_DISABLEVOIP", 
    "CLIENT_COMMENDATIONS_COMMS_MUTUAL", 
    "CLIENT_COMMENDATIONS_COMMS_RECEIVED", 
    "CLIENT_COMMENDATIONS_COMMS_SENT", 
    "CLIENT_COMP7_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_ALLIES", 
    "CLIENT_DYNSQUAD_CREATED_ENEMIES", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_USER", 
    "CLIENT_DYNSQUAD_INVITERECEIVED", 
    "CLIENT_DYNSQUAD_INVITERECEIVED_ANONYMIZED", 
    "CLIENT_DYNSQUAD_INVITESENT", 
    "CLIENT_ERRORS_COMMANDINCOOLDOWN_SUSPENDEDTEXT", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN_WO_PERIOD", 
    "CLIENT_ERROR_BROADCASTINCOOLDOWN", 
    "CLIENT_ERROR_CHANNEL_ENUM", 
    "CLIENT_ERROR_CHANNEL_LIMIT_REACHED", 
    "CLIENT_ERROR_CHANNEL_NAME_ALREADY_EXISTS", 
    "CLIENT_ERROR_CHANNEL_NAME_EMPTY", 
    "CLIENT_ERROR_CHANNEL_NAME_INVALID", 
    "CLIENT_ERROR_CHANNEL_PASSWORDS_NOT_EQUALS", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_EMPTY", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_INVALID", 
    "CLIENT_ERROR_CHANNEL_RETYPE_EMPTY", 
    "CLIENT_ERROR_CHANNEL_RETYPE_INVALID", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_LIMITED", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_UNLIMITED", 
    "CLIENT_ERROR_COMMAND_GENERIC_ERROR", 
    "CLIENT_ERROR_COMMAND_IN_COOLDOWN_WO_NAME", 
    "CLIENT_ERROR_COMMAND_NOT_SUPPORTED", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_PERIOD", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_TYPE", 
    "CLIENT_ERROR_COMMAND_WRONG_PLAYER_NAME", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_CONTACT_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ENUM", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_APPROVED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_CANCELED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_RQ_PROCESS", 
    "CLIENT_ERROR_CONTACT_GROUP_EMPTY", 
    "CLIENT_ERROR_CONTACT_GROUP_EXISTS", 
    "CLIENT_ERROR_CONTACT_GROUP_INVALID_NAME", 
    "CLIENT_ERROR_CONTACT_GROUP_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_MUTED_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_NOTE_EMPTY", 
    "CLIENT_ERROR_CONTACT_NOTE_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_LIMIT_CHANNEL_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_ENUM", 
    "CLIENT_ERROR_LIMIT_GROUP_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_MAX_BLOCK_ITEMS", 
    "CLIENT_ERROR_LIMIT_MAX_GROUP", 
    "CLIENT_ERROR_LIMIT_MAX_ROSTER_ITEMS", 
    "CLIENT_ERROR_LIMIT_NOTE_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_PWD_INVALID_LENGTH", 
    "CLIENT_ERROR_SHARED_DBID_INVALID", 
    "CLIENT_ERROR_SHARED_ENUM", 
    "CLIENT_ERROR_SHARED_GENERIC", 
    "CLIENT_ERROR_SHARED_LOCKED", 
    "CLIENT_ERROR_SHARED_NAME_EMPTY", 
    "CLIENT_ERROR_SHARED_NAME_INVALID", 
    "CLIENT_ERROR_SHARED_NOT_CONNECTED", 
    "CLIENT_ERROR_SHARED_NOT_SUPPORTED", 
    "CLIENT_ERROR_SHARED_TRY_LATER", 
    "CLIENT_ERROR_SHARED_WAITING_BEFORE_START", 
    "CLIENT_ERROR_SHARED_WRONG_ARGS", 
    "CLIENT_INFORMATION_ADDTOFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_EMPTYSEARCHRESULT_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_SETMUTED_MESSAGE", 
    "CLIENT_INFORMATION_UNSETMUTED_MESSAGE", 
    "CLIENT_WARNING_AFKWARNING_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_TITLE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_TITLE", 
    "COMMAND_ACCEPTINVITE", 
    "COMMAND_ADDFRIEND", 
    "COMMAND_ADDIGNORED", 
    "COMMAND_BROADCAST", 
    "COMMAND_CREATECHATCHANNEL", 
    "COMMAND_CREATEINVITE", 
    "COMMAND_CREATEPRIVATE", 
    "COMMAND_FINDCHATCHANNELS", 
    "COMMAND_FINDUSER", 
    "COMMAND_GETACTIVEINVITES", 
    "COMMAND_GETARCHIVEINVITES", 
    "COMMAND_GETMEMBERSCOUNT", 
    "COMMAND_LEAVECHATCHANNEL", 
    "COMMAND_REJECTINVITE", 
    "COMMAND_REMOVEFRIEND", 
    "COMMAND_REMOVEIGNORED", 
    "COMMAND_REQUESTCHATCHANNELMEMBERS", 
    "COMMAND_REQUESTSYSTEMCHATCHANNELS", 
    "COMMAND_SETMUTED", 
    "COMMAND_SUCCESS_ENUM", 
    "COMMAND_SUCCESS_USERBAN", 
    "COMMAND_SUCCESS_USERUNBAN", 
    "COMMAND_UNSETMUTED", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_MANAGEGROUPVIEW_TOOLTIPS_INPUT", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_SEARCH_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_SEARCH_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_SEARCHCREDENTIALS_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_SEARCHDISABLED_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_ADDGROUP_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_ADDGROUP_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_EXTERNALSEARCH_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_EXTERNALSEARCH_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_SEARCH_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_SEARCH_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_SETTINGS_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_SETTINGS_HEADER", 
    "CONTACTS_TOOLTIPS_SEARCHINPUT_CREDENTIALS", 
    "CUSTOM_CLIENT_ACTION_ADMIN_CHAT_COMMAND", 
    "DIALOGS_BSCHANNEL_CONTEXT_KICKPLAYER", 
    "DIALOGS_CHANNELS_BUTTONS_CLOSE", 
    "DIALOGS_CHANNELS_BUTTONS_CREATE", 
    "DIALOGS_CHANNELS_BUTTONS_SEARCHANDJOIN", 
    "DIALOGS_CHANNELS_TITLE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_BUTTONS_CONNECT", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_ERRORS_INVALIDPASSWORD_MESSAGE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_ERRORS_INVALIDPASSWORD_TITLE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_INFO", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_PASSWORD", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_WARRNING", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_TITLE", 
    "DIALOGS_CONTACTS_BUTTONS_CLOSE", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOCLAN", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOFRIENDS", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOIGNORED", 
    "DIALOGS_CONTACTS_CONTACT_COPYTOCLIPBORAD", 
    "DIALOGS_CONTACTS_CONTACT_CREATEPRIVATECHANNEL", 
    "DIALOGS_CONTACTS_CONTACT_MONEYTRANSFER", 
    "DIALOGS_CONTACTS_CONTACT_REMOVEFROMFRIENDS", 
    "DIALOGS_CONTACTS_CONTACT_REMOVEFROMIGNORED", 
    "DIALOGS_CONTACTS_CONTACT_USERINFO", 
    "DIALOGS_CONTACTS_GROUP_SORTBYNAME", 
    "DIALOGS_CONTACTS_GROUP_SORTBYSTATUS", 
    "DIALOGS_CONTACTS_TITLE", 
    "DIALOGS_CONTACTS_TREE_CLAN", 
    "DIALOGS_CONTACTS_TREE_FRIENDS", 
    "DIALOGS_CONTACTS_TREE_FRIENDSHIP_REQUEST", 
    "DIALOGS_CONTACTS_TREE_IGNORED", 
    "DIALOGS_CONTACTS_TREE_MUTED", 
    "DIALOGS_CREATECHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_CREATECHANNEL_BUTTONS_CREATE", 
    "DIALOGS_CREATECHANNEL_LABELS_AUTONAME", 
    "DIALOGS_CREATECHANNEL_LABELS_FILLPASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_NAME", 
    "DIALOGS_CREATECHANNEL_LABELS_PASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_RETYPEPASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_USEPASSWORD", 
    "DIALOGS_CREATECHANNEL_TITLE", 
    "DIALOGS_EVENTSQUAD_VEHICLE", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFY", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFYMULTITEAM", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFYRANGE", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_DOMINATION_MAX", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_DOMINATION_MIN", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_STEELHUNTING", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES_DOMINATION", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES_STEELHUNTING", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_JOIN", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_SEARCH", 
    "DIALOGS_SEARCHCHANNEL_LABELS_RESULT", 
    "DIALOGS_SEARCHCHANNEL_LABELS_SEARCH", 
    "DIALOGS_SEARCHCHANNEL_TITLE", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_ADDTOFRIENDS", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_ADDTOIGNORED", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_CLOSE", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_SEARCH", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_USERINFO", 
    "DIALOGS_SEARCHCONTACT_LABELS_RESULT", 
    "DIALOGS_SEARCHCONTACT_LABELS_SEARCH", 
    "DIALOGS_SEARCHCONTACT_TITLE", 
    "DIALOGS_SERVICECHANNEL_TITLE", 
    "DIALOGS_SIMPLESQUAD_EPICBATTLE_VEHICLERESTRICTION", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_BATTLEROYALEHINT", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_EPICBATTLEFORMATIONRESTRICTION", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_EVENTFORMATIONRESTRICTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.chat_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.chat_error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.client_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.client_error_channel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.client_error_contact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.client_error_limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.client_error_shared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.command_success

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.currencyUpdateSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operationName, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.listview_emptylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.personalMissionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.server_error_user_room_creation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER_SCOPE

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

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.PROTO_TYPE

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

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "buildList", 
    "emptyItem", 
    "onExcludeFromSearch"
  ], 
  "bases": [
    "messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider"
  ]
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider.buildList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider.emptyItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider.onExcludeFromSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.TARGET_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CHANNEL_CAROUSEL", 
    "CHAT_MANAGEMENT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.g_windowsStoredData

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_WindowsStoredDataManager__targetMask", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "_WindowsStoredDataManager__isStarted", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "_WindowsStoredDataManager__storedData", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__supported", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_WindowsStoredDataManager__trustedCriteria", 
      "type": "collections.defaultdict"
    }, 
    {
      "name": "_WindowsStoredDataManager__loader", 
      "type": "gui.doc_loaders.WindowsStoredDataLoader.WindowsStoredDataLoader"
    }
  ], 
  "class": "gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.proto_getter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "get"
  ], 
  "bases": [
    "messenger.proto._proto_type_getter"
  ]
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.proto_getter"
}

### messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.stored_window

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

## Relationships

- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler.onSearchComplete (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler.onExcludeFromSearch (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ISearchHandler.onSearchFailed (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.DATA_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow - **INHERITS** -> messenger.gui.Scaleform.meta.ChannelsManagementWindowMeta.ChannelsManagementWindowMeta (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow - **INHERITS** -> messenger.proto.interfaces.ISearchHandler (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.onWindowClose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow._populate (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow._ChannelsManagementWindow__setInitialGeometry (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.getSearchLimitLabel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.onSearchFailed (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.joinToChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.createChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow._dispose (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.onSearchComplete (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindow.searchToken (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.TARGET_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider - **INHERITS** -> messenger.gui.Scaleform.data.search_data_providers.SearchDataProvider (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider.buildList (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider.emptyItem (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.SearchChannelsDataProvider.onExcludeFromSearch (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.managers.windows_stored_data._WindowsStoredDataManager (Instance found in module global namespace)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.client_action (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.client_error_limit (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.client_error_shared (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.chat_action (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.personalMissionText (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.chat_error (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.client_error_contact (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.client_error_channel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.command_success (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.MESSENGER.listview_emptylist (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **INHERITS** -> messenger.gui.interfaces.IGUIEntry (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onPlayerEnterChannelByAction (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.addClientMessage (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.channelsCtrl (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleRqActivateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onMessageReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleRqDeactivateChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_PROPERTY** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.carouselHandler (Runtime property descriptor)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.close (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onErrorReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onHistoryReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onCommandReceived (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleRqExitFromChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.clear (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.show (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry.init (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onChannelInfoUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__setView4Ctrl (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleLobbyChannelCtlInited (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleLobbyChannelCtlDestroyed (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__me_onConnectingToSecureChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handlePrbChannelControllerInited (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleLazyChannelCtlInited (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.LobbyEntry._LobbyEntry__handleLazyChannelCtlDestroyed (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.stored_window - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.proto_getter - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta - **INHERITS** -> gui.Scaleform.framework.entities.abstract.AbstractWindowView.AbstractWindowView (Runtime class __bases__)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.as_hideChannelNameInputS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.as_getDataProviderS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.getSearchLimitLabel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.as_freezSearchButtonS (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.joinToChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.createChannel (Runtime class dictionary)
- messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta - **DECLARES_METHOD** -> messenger.gui.Scaleform.view.lobby.ChannelsManagementWindow.ChannelsManagementWindowMeta.searchToken (Runtime class dictionary)