# messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers
- **Objects:** 74
- **Updated:** 2026-12-02 11:21:48

## Objects

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/gui/Scaleform/channels/bw_chat2/lobby_controllers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BWMemberEntity", 
    "EVENT_BUS_SCOPE", 
    "ILegacyListener", 
    "LobbyChannelController", 
    "LobbyLayout", 
    "MESSENGER_LIMITS", 
    "MessengerEvent", 
    "PREBATTLE_ROSTER", 
    "PROTO_TYPE", 
    "TrainingChannelController", 
    "UnitChannelController", 
    "absolute_import", 
    "g_eventBus", 
    "g_messengerEvents", 
    "getBroadcastIsInCoolDownMessage", 
    "proto_getter"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getDatabaseID", 
    "getProtoType"
  ], 
  "bases": [
    "messenger.proto.entities.MemberEntity"
  ]
}

**Additional Topics:** Entities and Components, Social Features and Communication, BigWorld Engine, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity.getDatabaseID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity"
}

**Additional Topics:** Entities and Components, Social Features and Communication, BigWorld Engine, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity.getProtoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity"
}

**Additional Topics:** Entities and Components, Social Features and Communication, BigWorld Engine, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerRosterChanged", 
    "onPlayerStateChanged", 
    "onPlayerTeamNumberChanged", 
    "onPropertyUpdated", 
    "onRostersChanged", 
    "onSettingUpdated", 
    "onTeamStatesReceived"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerRosterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, actorInfo, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerTeamNumberChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPropertyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, propertyName, propertyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onRostersChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, rosters, full)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onSettingUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onTeamStatesReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, team1State, team2State)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LobbyChannelController__me_onUserActionReceived", 
    "_LobbyChannelController__me_onUsersListReceived", 
    "_addListeners", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "_removeListeners"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, user, shadowMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUsersListReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._fireDestroyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Social Features and Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._fireInitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_addListeners", 
    "_broadcast", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "_format", 
    "_onModuleDispose", 
    "_refreshMembersDP", 
    "_removeListeners", 
    "activate", 
    "addCommand", 
    "addMessage", 
    "clear", 
    "deactivate", 
    "fireDestroyEvent", 
    "fireInitEvent", 
    "getChannel", 
    "getHistory", 
    "getMemInputText", 
    "isJoined", 
    "removeMembersDP", 
    "removeView", 
    "sendMessage", 
    "setHistory", 
    "setMemInputText", 
    "setMembersDP", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.interfaces.IChannelController"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._fireDestroyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._fireInitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._onModuleDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._refreshMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.addMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.deactivate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.fireDestroyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.fireInitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.getChannel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.getHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.getMemInputText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Controls and Input

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.isJoined

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.removeMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.removeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.sendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, history)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setMemInputText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Controls and Input

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setMembersDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, membersDP)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.MESSENGER_LIMITS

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

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.MessengerEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BATTLE_CHANNEL_CTRL_DESTROY", 
    "BATTLE_CHANNEL_CTRL_INITED", 
    "LAZY_CHANNEL_CTRL_DESTROYED", 
    "LAZY_CHANNEL_CTRL_INITED", 
    "LOBBY_CHANNEL_CTRL_DESTROYED", 
    "LOBBY_CHANNEL_CTRL_INITED", 
    "PRB_CHANNEL_CTRL_DESTROYED", 
    "PRB_CHANNEL_CTRL_INITED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PREBATTLE_ROSTER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL", 
    "ASSIGNED", 
    "ASSIGNED_IN_TEAM1", 
    "ASSIGNED_IN_TEAM2", 
    "PREBATTLE_RANGES", 
    "UNASSIGNED", 
    "UNASSIGNED_IN_TEAM1", 
    "UNASSIGNED_IN_TEAM2", 
    "UNKNOWN", 
    "getRange"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PREBATTLE_ROSTER.getRange

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PREBATTLE_ROSTER"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PROTO_TYPE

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

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_buildMembersList", 
    "_removeListeners", 
    "onPlayerAdded", 
    "onPlayerRemoved", 
    "onPlayerStateChanged", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController", 
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController._buildMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.onPlayerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.onPlayerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, playerInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.onPlayerStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity, roster, accountInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController"
}

**Additional Topics:** Social Features and Communication, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_broadcast", 
    "_fireDestroyEvent", 
    "_fireInitEvent", 
    "_format", 
    "_getChat", 
    "canSendMessage", 
    "getHistory", 
    "proto", 
    "sendCommand", 
    "setView"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.layout.LobbyLayout"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._fireDestroyEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController"
}

**Additional Topics:** Social Features and Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._fireInitEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._format

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._getChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.canSendMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.getHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.sendCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController"
}

**Additional Topics:** Social Features and Communication

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.getBroadcastIsInCoolDownMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (coolDown)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.proto_getter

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

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

### messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.proto_getter"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables

## Relationships

- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **INHERITS** -> messenger.gui.interfaces.IChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.activate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._onModuleDispose (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.getChannel (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.removeView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.isJoined (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.removeMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.addMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.deactivate (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._format (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.clear (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.setMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.getMemInputText (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.sendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._refreshMembersDP (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout.addCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyLayout._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.onPlayerStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController._buildMembersList (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.onPlayerAdded (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.onPlayerRemoved (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.TrainingChannelController.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity - **INHERITS** -> messenger.proto.entities.MemberEntity (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity.getDatabaseID (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.BWMemberEntity.getProtoType (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PREBATTLE_ROSTER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PREBATTLE_ROSTER - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.PREBATTLE_ROSTER.getRange (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._addListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUsersListReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._LobbyChannelController__me_onUserActionReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.LobbyChannelController._removeListeners (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.MessengerEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.layout.LobbyLayout (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._fireInitEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._getChat (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._format (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.getHistory (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._fireDestroyEvent (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.canSendMessage (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.sendCommand (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController.setView (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.UnitChannelController._broadcast (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyIntroListener (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPropertyUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerTeamNumberChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onRostersChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerStateChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onSettingUpdated (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onTeamStatesReceived (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerAdded (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerRemoved (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.ILegacyListener.onPlayerRosterChanged (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.proto_getter - **DECLARES_METHOD** -> messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.proto_getter.get (Runtime class dictionary)
- messenger.gui.Scaleform.channels.bw_chat2.lobby_controllers.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)