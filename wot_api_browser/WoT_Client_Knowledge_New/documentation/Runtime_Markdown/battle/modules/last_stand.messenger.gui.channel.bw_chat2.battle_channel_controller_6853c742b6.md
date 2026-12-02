# last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller
- **Objects:** 24
- **Updated:** 2026-12-02 11:21:39

## Objects

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/messenger/gui/channel/bw_chat2/battle_channel_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BigWorld", 
    "LSMarkerComponentNames", 
    "LSMarkersType", 
    "LSTeamChannelController", 
    "MESSENGER_ACTION_IDS", 
    "MESSENGER_COMMAND_TYPE", 
    "R", 
    "TeamChannelController", 
    "absolute_import", 
    "backport", 
    "g_settings", 
    "types", 
    "viewitems"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.BATTLE_CHAT_COMMAND_NAMES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "AFFIRMATIVE", 
    "ATTACKING_BASE", 
    "ATTACKING_ENEMY", 
    "ATTACKING_ENEMY_WITH_SPG", 
    "ATTACKING_OBJECTIVE", 
    "ATTACK_BASE", 
    "ATTACK_ENEMY", 
    "ATTACK_OBJECTIVE", 
    "ATTENTION_TO_POSITION", 
    "CANCEL_REPLY", 
    "CLEAR_CHAT_COMMANDS", 
    "COMMENDATION", 
    "CONFIRM", 
    "DEFENDING_BASE", 
    "DEFENDING_OBJECTIVE", 
    "DEFEND_BASE", 
    "DEFEND_OBJECTIVE", 
    "EPIC_GLOBAL_CENTER", 
    "EPIC_GLOBAL_EAST", 
    "EPIC_GLOBAL_HQ_ATK", 
    "EPIC_GLOBAL_HQ_DEF", 
    "EPIC_GLOBAL_SAVE_TANKS_ATK", 
    "EPIC_GLOBAL_SAVE_TANKS_DEF", 
    "EPIC_GLOBAL_TIME_ATK", 
    "EPIC_GLOBAL_TIME_DEF", 
    "EPIC_GLOBAL_WEST", 
    "EVENT_CHAT_1", 
    "EVENT_CHAT_1_EX", 
    "EVENT_CHAT_2", 
    "EVENT_CHAT_2_EX", 
    "EVENT_CHAT_3", 
    "EVENT_CHAT_3_EX", 
    "EVENT_CHAT_4", 
    "EVENT_CHAT_4_EX", 
    "EVENT_CHAT_5", 
    "EVENT_CHAT_5_EX", 
    "EVENT_CHAT_6", 
    "EVENT_CHAT_6_EX", 
    "EVENT_CHAT_7", 
    "EVENT_CHAT_7_EX", 
    "FLAG_POINT", 
    "GOING_THERE", 
    "HELPME", 
    "MOVE_TO_TARGET_POINT", 
    "MOVING_TO_TARGET_POINT", 
    "NAVIGATION_POINT", 
    "NEGATIVE", 
    "OVERHEATEDGUN", 
    "POSITIVE", 
    "PREBATTLE_WAYPOINT", 
    "RELOADINGGUN", 
    "RELOADING_CASSETE", 
    "RELOADING_READY", 
    "RELOADING_READY_CASSETE", 
    "RELOADING_UNAVAILABLE", 
    "REPLY", 
    "SHOOTING_POINT", 
    "SOS", 
    "SPG_AIM_AREA", 
    "SUPPORTING_ALLY", 
    "THANKS", 
    "TURNBACK", 
    "VEHICLE_SPOTPOINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSMarkerComponentNames

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CAMP", 
    "MAGNUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Equipment and Consumables

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSMarkersType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CAMP", 
    "MAGNUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSTeamChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_BASE_RELATED_COMMANDS_NAME", 
    "_formatCommand"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSTeamChannelController._formatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSTeamChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS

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

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Entities and Components, Equipment and Consumables

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_COMMAND_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ADMIN", 
    "BATTLE", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration, Entities and Components, Equipment and Consumables

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_broadcast", 
    "_formatCommand", 
    "filterMessage", 
    "isEnabled", 
    "sendCommand"
  ], 
  "bases": [
    "messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController"
  ]
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController._broadcast

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController._formatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController.filterMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController.sendCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication, Entities and Components, Equipment and Consumables

## Relationships

- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSMarkersType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSTeamChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers.TeamChannelController (Runtime class __bases__)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSTeamChannelController - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSTeamChannelController._formatCommand (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.LSMarkerComponentNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController - **INHERITS** -> messenger.gui.Scaleform.channels.bw_chat2.battle_controllers._ChannelController (Runtime class __bases__)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController._formatCommand (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController.filterMessage (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController.sendCommand (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController.isEnabled (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.TeamChannelController._broadcast (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_COMMAND_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller - **IMPORTS** -> types (Runtime module namespace reference)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.unitChatCommandFromActionID (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.adminChatCommandFromActionID (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.getActionName (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.battleChatCommandFromActionID (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isUnitChatAction (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isChatActionSusceptibleToBan (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.MESSENGER_ACTION_IDS.isBattleChatAction (Runtime class dictionary)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.messenger.gui.channel.bw_chat2.battle_channel_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)