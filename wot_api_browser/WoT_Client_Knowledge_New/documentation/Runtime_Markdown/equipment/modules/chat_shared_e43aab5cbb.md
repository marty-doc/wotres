# chat_shared

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/chat_shared
- **Objects:** 184
- **Updated:** 2026-12-02 10:57:58

## Objects

### chat_shared

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/chat_shared.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 166, 
  "attribute_names": [
    "ActiveChannelsLimitReached", 
    "AddFriendError", 
    "AddIgnoredError", 
    "AttributeEnumItem", 
    "BATTLE_CHAT_COMMANDS_BY_NAMES", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BanCommandProcessor", 
    "BaseChatCommandProcessor", 
    "CHAT_ACTIONS", 
    "CHAT_CHANNEL_BATTLE", 
    "CHAT_CHANNEL_BATTLE_TEAM", 
    "CHAT_CHANNEL_CLAN", 
    "CHAT_CHANNEL_DESTROYING", 
    "CHAT_CHANNEL_NOTIFY_MEMBERS_COUNT", 
    "CHAT_CHANNEL_NOTIFY_MEMBERS_DELTA", 
    "CHAT_CHANNEL_NOTIFY_MEMBERS_IN_OUT", 
    "CHAT_CHANNEL_NOTIFY_MEMBERS_MASK", 
    "CHAT_CHANNEL_NOT_NOTIFY_MEMBERS_IN_OUT", 
    "CHAT_CHANNEL_PREBATTLE", 
    "CHAT_CHANNEL_PREBATTLE_CLAN", 
    "CHAT_CHANNEL_PRIVATE", 
    "CHAT_CHANNEL_SQUAD", 
    "CHAT_CHANNEL_TEAM", 
    "CHAT_CHANNEL_TOURNAMENT", 
    "CHAT_CHANNEL_TRAINING", 
    "CHAT_CHANNEL_UNIT", 
    "CHAT_CHANNEL_VOICE", 
    "CHAT_COMMANDS", 
    "CHAT_LOG", 
    "CHAT_MEMBER_BAN_TYPE", 
    "CHAT_MEMBER_GROUP", 
    "CHAT_MEMBER_ROLE", 
    "CHAT_MEMBER_STATUSES", 
    "CHAT_RESPONSES", 
    "CHAT_STATUS", 
    "ChannelEntityUnreachable", 
    "ChannelNotExists", 
    "ChatActionHandlers", 
    "ChatBannedError", 
    "ChatChannelKeyPrefix", 
    "ChatCommandError", 
    "ChatCommandInCooldown", 
    "ChatCommandNotAllowedError", 
    "ChatError", 
    "ChatException", 
    "ChatSQLError", 
    "CreatePrivateError", 
    "Enumeration", 
    "Event", 
    "IncorrectCharacter", 
    "IncorrectCommandArgumentError", 
    "InviteCommandError", 
    "InviteCreateError", 
    "InviteCreationNotAllowed", 
    "LOG_ERROR", 
    "MESSAGE_FILTER_TYPE", 
    "MapRemovalReason", 
    "MemberAlreadyBanned", 
    "MemberAlreadyModerator", 
    "MemberNotModerator", 
    "NOTIFICATION_GROUP", 
    "NoArgsCommandProcessor", 
    "OneStringArgCommandProcessor", 
    "RESTRICTION_TYPE", 
    "SM_REQUEST_INTERNAL_SYS_MESSAGES_FLAG", 
    "SM_REQUEST_PERSONAL_MESSAGES_FLAG", 
    "SM_REQUEST_SYSTEM_MESSAGES_FLAG", 
    "SYS_MESSAGE_IMPORTANCE", 
    "SYS_MESSAGE_TYPE", 
    "SetMutedError", 
    "SoftException", 
    "USERS_ROSTER_FRIEND", 
    "USERS_ROSTER_IGNORED", 
    "USERS_ROSTER_VOICE_MUTED", 
    "UnsetMutedError", 
    "UserBanCommandProcessor", 
    "UserBannedError", 
    "UserCommandProcessor", 
    "UserIgnoredError", 
    "UserNotExists", 
    "UserUnbanCommandProcessor", 
    "UsersRosterLimitReached", 
    "_checkRosterAccessBitmask", 
    "_g_chatCommandProcessors", 
    "_g_chatadmins", 
    "_testChannelFlag", 
    "_testFlags", 
    "absolute_import", 
    "basestring", 
    "boundActionResponseFilter", 
    "buildChannelsKey", 
    "buildChatActionData", 
    "compressSysMessage", 
    "constants", 
    "decompressSysMessage", 
    "g_chatCooldownData", 
    "getChannelsIDFromKey", 
    "getMembersListMode", 
    "getOperationCooldownPeriod", 
    "initChatCooldownData", 
    "isArenaBattleTeamFlags", 
    "isBattleChatCommand", 
    "isBattleChatCommandIdx", 
    "isBattleTeamFlags", 
    "isChannelChatCommand", 
    "isChannelChatCommandIdx", 
    "isChannelDestroying", 
    "isChannelDestroyingFlags", 
    "isChannelHasVoice", 
    "isChannelHasVoiceFlags", 
    "isChannelSecured", 
    "isChatAdmin", 
    "isClanChannel", 
    "isClanChannelFlags", 
    "isCommandMessage", 
    "isFromFriendRoster", 
    "isFromIgnoreRoster", 
    "isInviteCommand", 
    "isInviteCommandIdx", 
    "isMembersListSupported", 
    "isMembersListSupportedByFlags", 
    "isOperationInCooldown", 
    "isPermanentBan", 
    "isPrebattleChannel", 
    "isPrebattleChannelFlags", 
    "isPrebattleClanChannelFlags", 
    "isPrivateChannel", 
    "isRegularChannel", 
    "isRegularChannelFlags", 
    "isSkipBanCheckForChatCommand", 
    "isSkipBanCheckForCommandIdx", 
    "isSquadChannel", 
    "isTeamChannel", 
    "isTournamentChannelFlags", 
    "isTrainingChannel", 
    "isUserCommand", 
    "isUserCommandIdx", 
    "isVoiceMuted", 
    "long", 
    "noexcept", 
    "parseCommandMessage", 
    "pickle", 
    "setMembersListMode", 
    "time", 
    "verifyCommandData", 
    "wraps", 
    "zlib"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.ActiveChannelsLimitReached

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.ActiveChannelsLimitReached._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ActiveChannelsLimitReached"
}

**Additional Topics:** Social Features and Communication

### chat_shared.AddFriendError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.AddFriendError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.AddFriendError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.AddIgnoredError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.AddIgnoredError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.AddIgnoredError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.AttributeEnumItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_AttributeEnumItem__data", 
    "get"
  ], 
  "bases": [
    "enumerations.EnumItem"
  ]
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### chat_shared.AttributeEnumItem.get

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.AttributeEnumItem"
}

**Additional Topics:** Social Features and Communication, XML and Game Configuration

### chat_shared.BATTLE_CHAT_COMMAND_NAMES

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

**Additional Topics:** Battle Logic, Social Features and Communication

### chat_shared.BanCommandProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_makeTuple", 
    "verifyParsedData"
  ], 
  "bases": [
    "chat_shared.BaseChatCommandProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.BanCommandProcessor._makeTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.BanCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.BanCommandProcessor.verifyParsedData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.BanCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.BaseChatCommandProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_BaseChatCommandProcessor__verifyRawData", 
    "_adjustTupleDataTypes", 
    "_command", 
    "_makeTuple", 
    "_verifyTupledData", 
    "parseRawData", 
    "set_command", 
    "verifyParsedData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.BaseChatCommandProcessor._BaseChatCommandProcessor__verifyRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.BaseChatCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.BaseChatCommandProcessor._adjustTupleDataTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.BaseChatCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.BaseChatCommandProcessor._command

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "chat_shared.BaseChatCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.BaseChatCommandProcessor._makeTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.BaseChatCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.BaseChatCommandProcessor._verifyTupledData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dataAsTuple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.BaseChatCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.BaseChatCommandProcessor.parseRawData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.BaseChatCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.BaseChatCommandProcessor.set_command

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.BaseChatCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.BaseChatCommandProcessor.verifyParsedData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.BaseChatCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.CHAT_CHANNEL_BATTLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### chat_shared.CHAT_CHANNEL_BATTLE_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### chat_shared.CHAT_CHANNEL_CLAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

512

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### chat_shared.CHAT_CHANNEL_DESTROYING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

16

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Damage and Destruction, Social Features and Communication

### chat_shared.CHAT_CHANNEL_NOTIFY_MEMBERS_COUNT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### chat_shared.CHAT_CHANNEL_NOTIFY_MEMBERS_DELTA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### chat_shared.CHAT_CHANNEL_NOTIFY_MEMBERS_IN_OUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### chat_shared.CHAT_CHANNEL_NOTIFY_MEMBERS_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### chat_shared.CHAT_CHANNEL_NOT_NOTIFY_MEMBERS_IN_OUT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### chat_shared.CHAT_CHANNEL_PREBATTLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### chat_shared.CHAT_CHANNEL_PREBATTLE_CLAN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1024

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Clans and Team Play, Social Features and Communication

### chat_shared.CHAT_CHANNEL_PRIVATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

8

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### chat_shared.CHAT_CHANNEL_SQUAD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

64

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### chat_shared.CHAT_CHANNEL_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

128

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### chat_shared.CHAT_CHANNEL_TOURNAMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2048

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### chat_shared.CHAT_CHANNEL_TRAINING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

32

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### chat_shared.CHAT_CHANNEL_UNIT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4096

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### chat_shared.CHAT_CHANNEL_VOICE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

256

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Sound and Audio, Social Features and Communication

### chat_shared.CHAT_LOG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ACTIONS", 
    "MESSAGES", 
    "NONE"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication

### chat_shared.CHAT_STATUS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "NONE_OR_DESTROYED", 
    "OK", 
    "ORIGIN_DISCONNECTED"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChannelEntityUnreachable

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatException"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### chat_shared.ChannelEntityUnreachable._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChannelEntityUnreachable"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Social Features and Communication

### chat_shared.ChannelNotExists

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatException"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChannelNotExists._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChannelNotExists"
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChatActionHandlers

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_clear", 
    "_getActionHandlers", 
    "_onEntityDestroy", 
    "_onEntityInit", 
    "_onEntityRestore", 
    "_subscribeActionHandler", 
    "_unsubscribeActionHandler"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### chat_shared.ChatActionHandlers._clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChatActionHandlers"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### chat_shared.ChatActionHandlers._getActionHandlers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChatActionHandlers"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### chat_shared.ChatActionHandlers._onEntityDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChatActionHandlers"
}

**Additional Topics:** BigWorld Engine, Damage and Destruction, Entities and Components, Events and Handlers

### chat_shared.ChatActionHandlers._onEntityInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChatActionHandlers"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Social Features and Communication

### chat_shared.ChatActionHandlers._onEntityRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChatActionHandlers"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Social Features and Communication

### chat_shared.ChatActionHandlers._subscribeActionHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionId, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChatActionHandlers"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### chat_shared.ChatActionHandlers._unsubscribeActionHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionId, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChatActionHandlers"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### chat_shared.ChatBannedError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChatBannedError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChatBannedError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChatChannelKeyPrefix

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

chatChannel_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChatCommandError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### chat_shared.ChatCommandError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChatCommandError"
}

**Additional Topics:** Crew and Skills, Social Features and Communication

### chat_shared.ChatCommandInCooldown

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChatCommandNotAllowedError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChatError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ChatError__get_message", 
    "_getMessage", 
    "message", 
    "messageArgs", 
    "response"
  ], 
  "bases": [
    "soft_exception.SoftException"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChatError._ChatError__get_message

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChatError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChatError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChatError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChatError.message

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "chat_shared.ChatError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChatError.messageArgs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "chat_shared.ChatError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChatError.response

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "chat_shared.ChatError"
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### chat_shared.ChatException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### chat_shared.ChatSQLError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.ChatSQLError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.ChatSQLError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.CreatePrivateError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.CreatePrivateError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.CreatePrivateError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.Enumeration

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

<member '__doc__' of 'Enumeration' objects>

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_Enumeration__appendEnumItem", 
    "_Enumeration__appendEnumItems", 
    "_Enumeration__idxLookup", 
    "_Enumeration__lookup", 
    "all", 
    "inject", 
    "keys", 
    "lookup", 
    "of"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.Enumeration._Enumeration__appendEnumItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, enumItem, instance, uniqueNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.Enumeration"
}

**Additional Topics:** Social Features and Communication

### chat_shared.Enumeration._Enumeration__appendEnumItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enumList, instance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.Enumeration"
}

**Additional Topics:** Social Features and Communication

### chat_shared.Enumeration.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.Enumeration"
}

**Additional Topics:** Social Features and Communication

### chat_shared.Enumeration.inject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.Enumeration"
}

**Additional Topics:** Social Features and Communication

### chat_shared.Enumeration.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.Enumeration"
}

**Additional Topics:** Social Features and Communication

### chat_shared.Enumeration.lookup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.Enumeration"
}

**Additional Topics:** Social Features and Communication

### chat_shared.Enumeration.of

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.Enumeration"
}

**Additional Topics:** Social Features and Communication

### chat_shared.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### chat_shared.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.Event"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### chat_shared.IncorrectCharacter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.IncorrectCharacter._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.IncorrectCharacter"
}

**Additional Topics:** Social Features and Communication

### chat_shared.IncorrectCommandArgumentError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.InviteCommandError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Social Features and Communication, Crew and Skills

### chat_shared.InviteCommandError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.InviteCommandError"
}

**Additional Topics:** Social Features and Communication, Crew and Skills

### chat_shared.InviteCreateError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.InviteCommandError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.InviteCreationNotAllowed

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.InviteCreateError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.MESSAGE_FILTER_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EXCLUDE", 
    "INCLUDE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.MapRemovalReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "MAP_DISABLED", 
    "SLOT_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.MemberAlreadyBanned

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.MemberAlreadyModerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### chat_shared.MemberNotModerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.ChatCommandError"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### chat_shared.NoArgsCommandProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "chat_shared.BaseChatCommandProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.OneStringArgCommandProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_makeTuple"
  ], 
  "bases": [
    "chat_shared.BaseChatCommandProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.OneStringArgCommandProcessor._makeTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.OneStringArgCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.RESTRICTION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_BAN", 
    "BAN", 
    "CHAT_BAN", 
    "CLAN", 
    "MINORS_RESTRICTION", 
    "NONE", 
    "RANGE"
  ], 
  "bases": []
}

**Additional Topics:** Social Features and Communication

### chat_shared.SM_REQUEST_INTERNAL_SYS_MESSAGES_FLAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### chat_shared.SM_REQUEST_PERSONAL_MESSAGES_FLAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Social Features and Communication

### chat_shared.SM_REQUEST_SYSTEM_MESSAGES_FLAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration, Social Features and Communication

### chat_shared.SetMutedError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.SetMutedError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.SetMutedError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### chat_shared.USERS_ROSTER_FRIEND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### chat_shared.USERS_ROSTER_IGNORED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### chat_shared.USERS_ROSTER_VOICE_MUTED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Sound and Audio, Matchmaker and Matchmaking, Social Features and Communication

### chat_shared.UnsetMutedError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.UnsetMutedError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.UnsetMutedError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.UserBanCommandProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_UserBanCommandProcessor__BAN_TIME_RE", 
    "_makeTuple", 
    "re", 
    "verifyParsedData"
  ], 
  "bases": [
    "chat_shared.UserCommandProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.UserBanCommandProcessor._makeTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.UserBanCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.UserBanCommandProcessor.verifyParsedData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.UserBanCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.UserBannedError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.UserBannedError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.UserBannedError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.UserCommandProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_USER_BAN_TYPES"
  ], 
  "bases": [
    "chat_shared.BaseChatCommandProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.UserIgnoredError

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.UserIgnoredError._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.UserIgnoredError"
}

**Additional Topics:** Social Features and Communication

### chat_shared.UserNotExists

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatException"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_shared.UserNotExists._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.UserNotExists"
}

**Additional Topics:** Social Features and Communication

### chat_shared.UserUnbanCommandProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_makeTuple", 
    "verifyParsedData"
  ], 
  "bases": [
    "chat_shared.UserCommandProcessor"
  ]
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.UserUnbanCommandProcessor._makeTuple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.UserUnbanCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.UserUnbanCommandProcessor.verifyParsedData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.UserUnbanCommandProcessor"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication

### chat_shared.UsersRosterLimitReached

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getMessage"
  ], 
  "bases": [
    "chat_shared.ChatError"
  ]
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### chat_shared.UsersRosterLimitReached._getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.UsersRosterLimitReached"
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### chat_shared._checkRosterAccessBitmask

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rosterData, bitmask)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### chat_shared._testChannelFlag

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared._testFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flags, testedFlag)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text, Social Features and Communication

### chat_shared.boundActionResponseFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (response)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Social Features and Communication

### chat_shared.buildChannelsKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (id)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.buildChatActionData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.compressSysMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.decompressSysMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.getChannelsIDFromKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.getMembersListMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelNotifyFlags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### chat_shared.getOperationCooldownPeriod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (operation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### chat_shared.initChatCooldownData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isArenaBattleTeamFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Social Features and Communication

### chat_shared.isBattleChatCommand

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cmdName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Social Features and Communication

### chat_shared.isBattleChatCommandIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cmdIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Social Features and Communication

### chat_shared.isBattleTeamFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Social Features and Communication

### chat_shared.isChannelChatCommand

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cmdName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isChannelChatCommandIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cmdIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isChannelDestroying

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Social Features and Communication

### chat_shared.isChannelDestroyingFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Social Features and Communication

### chat_shared.isChannelHasVoice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Social Features and Communication

### chat_shared.isChannelHasVoiceFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Social Features and Communication

### chat_shared.isChannelSecured

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isChatAdmin

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (username)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isClanChannel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### chat_shared.isClanChannelFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### chat_shared.isCommandMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (message)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isFromFriendRoster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rosterData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication, Matchmaker and Matchmaking

### chat_shared.isFromIgnoreRoster

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rosterData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Matchmaker and Matchmaking, Social Features and Communication

### chat_shared.isInviteCommand

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cmdName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isInviteCommandIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cmdIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isMembersListSupported

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isMembersListSupportedByFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelNotifyFlags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isOperationInCooldown

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### chat_shared.isPermanentBan

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (banTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isPrebattleChannel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Social Features and Communication

### chat_shared.isPrebattleChannelFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Social Features and Communication

### chat_shared.isPrebattleClanChannelFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Clans and Team Play, Social Features and Communication

### chat_shared.isPrivateChannel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isRegularChannel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isRegularChannelFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isSkipBanCheckForChatCommand

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cmdName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isSkipBanCheckForCommandIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cmdIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isSquadChannel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isTeamChannel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isTournamentChannelFlags

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (flags)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### chat_shared.isTrainingChannel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelInfo)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### chat_shared.isUserCommand

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cmdName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isUserCommandIdx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cmdIdx)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.isVoiceMuted

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rosterData)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Social Features and Communication

### chat_shared.long

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

long(x=0) -> long
long(x, base=10) -> long

Convert a number or string to a long integer, or return 0L if no arguments
are given.  If x is floating point, the conversion truncates towards zero.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4L

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "bit_length", 
    "conjugate", 
    "denominator", 
    "imag", 
    "numerator", 
    "real"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Localization and Text, Social Features and Communication

### chat_shared.long.bit_length

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

long.bit_length() -> int or long

Number of bits necessary to represent self in binary.
>>> bin(37L)
'0b100101'
>>> (37L).bit_length()
6

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.long"
}

**Additional Topics:** Social Features and Communication

### chat_shared.long.conjugate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Returns self, the complex conjugate of any long.

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_shared.long"
}

**Additional Topics:** Social Features and Communication

### chat_shared.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.parseCommandMessage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.setMembersListMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (channelNotifyFlags, newMode)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Social Features and Communication

### chat_shared.verifyCommandData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_shared.wraps

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- chat_shared.MapRemovalReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- chat_shared.UserCommandProcessor - **INHERITS** -> chat_shared.BaseChatCommandProcessor (Runtime class __bases__)
- chat_shared.MESSAGE_FILTER_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- chat_shared.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- chat_shared.UsersRosterLimitReached - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.UsersRosterLimitReached - **DECLARES_METHOD** -> chat_shared.UsersRosterLimitReached._getMessage (Runtime class dictionary)
- chat_shared.BanCommandProcessor - **INHERITS** -> chat_shared.BaseChatCommandProcessor (Runtime class __bases__)
- chat_shared.BanCommandProcessor - **DECLARES_METHOD** -> chat_shared.BanCommandProcessor.verifyParsedData (Runtime class dictionary)
- chat_shared.BanCommandProcessor - **DECLARES_METHOD** -> chat_shared.BanCommandProcessor._makeTuple (Runtime class dictionary)
- chat_shared.InviteCreationNotAllowed - **INHERITS** -> chat_shared.InviteCreateError (Runtime class __bases__)
- chat_shared.long - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- chat_shared.long - **DECLARES_METHOD** -> chat_shared.long.conjugate (Runtime class dictionary)
- chat_shared.long - **DECLARES_METHOD** -> chat_shared.long.bit_length (Runtime class dictionary)
- chat_shared.ChannelNotExists - **INHERITS** -> chat_shared.ChatException (Runtime class __bases__)
- chat_shared.ChannelNotExists - **DECLARES_METHOD** -> chat_shared.ChannelNotExists._getMessage (Runtime class dictionary)
- chat_shared.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- chat_shared.UserNotExists - **INHERITS** -> chat_shared.ChatException (Runtime class __bases__)
- chat_shared.UserNotExists - **DECLARES_METHOD** -> chat_shared.UserNotExists._getMessage (Runtime class dictionary)
- chat_shared.ChatException - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.ChatCommandError - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.ChatCommandError - **DECLARES_METHOD** -> chat_shared.ChatCommandError._getMessage (Runtime class dictionary)
- chat_shared.UserBannedError - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.UserBannedError - **DECLARES_METHOD** -> chat_shared.UserBannedError._getMessage (Runtime class dictionary)
- chat_shared.SetMutedError - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.SetMutedError - **DECLARES_METHOD** -> chat_shared.SetMutedError._getMessage (Runtime class dictionary)
- chat_shared.OneStringArgCommandProcessor - **INHERITS** -> chat_shared.BaseChatCommandProcessor (Runtime class __bases__)
- chat_shared.OneStringArgCommandProcessor - **DECLARES_METHOD** -> chat_shared.OneStringArgCommandProcessor._makeTuple (Runtime class dictionary)
- chat_shared - **IMPORTS** -> zlib (Runtime module namespace reference)
- chat_shared.AddFriendError - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.AddFriendError - **DECLARES_METHOD** -> chat_shared.AddFriendError._getMessage (Runtime class dictionary)
- chat_shared.UserUnbanCommandProcessor - **INHERITS** -> chat_shared.UserCommandProcessor (Runtime class __bases__)
- chat_shared.UserUnbanCommandProcessor - **DECLARES_METHOD** -> chat_shared.UserUnbanCommandProcessor.verifyParsedData (Runtime class dictionary)
- chat_shared.UserUnbanCommandProcessor - **DECLARES_METHOD** -> chat_shared.UserUnbanCommandProcessor._makeTuple (Runtime class dictionary)
- chat_shared - **IMPORTS** -> future.moves.pickle (Runtime module namespace reference)
- chat_shared.AttributeEnumItem - **INHERITS** -> enumerations.EnumItem (Runtime class __bases__)
- chat_shared.AttributeEnumItem - **DECLARES_METHOD** -> chat_shared.AttributeEnumItem.get (Runtime class dictionary)
- chat_shared.IncorrectCommandArgumentError - **INHERITS** -> chat_shared.ChatCommandError (Runtime class __bases__)
- chat_shared.MemberAlreadyModerator - **INHERITS** -> chat_shared.ChatCommandError (Runtime class __bases__)
- chat_shared.ChatCommandInCooldown - **INHERITS** -> chat_shared.ChatCommandError (Runtime class __bases__)
- chat_shared.InviteCreateError - **INHERITS** -> chat_shared.InviteCommandError (Runtime class __bases__)
- chat_shared.ChannelEntityUnreachable - **INHERITS** -> chat_shared.ChatException (Runtime class __bases__)
- chat_shared.ChannelEntityUnreachable - **DECLARES_METHOD** -> chat_shared.ChannelEntityUnreachable._getMessage (Runtime class dictionary)
- chat_shared.Enumeration - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- chat_shared.Enumeration - **DECLARES_METHOD** -> chat_shared.Enumeration._Enumeration__appendEnumItem (Runtime class dictionary)
- chat_shared.Enumeration - **DECLARES_METHOD** -> chat_shared.Enumeration._Enumeration__appendEnumItems (Runtime class dictionary)
- chat_shared.Enumeration - **DECLARES_METHOD** -> chat_shared.Enumeration.keys (Runtime class dictionary)
- chat_shared.Enumeration - **DECLARES_METHOD** -> chat_shared.Enumeration.of (Runtime class dictionary)
- chat_shared.Enumeration - **DECLARES_METHOD** -> chat_shared.Enumeration.all (Runtime class dictionary)
- chat_shared.Enumeration - **DECLARES_METHOD** -> chat_shared.Enumeration.lookup (Runtime class dictionary)
- chat_shared.Enumeration - **DECLARES_METHOD** -> chat_shared.Enumeration.inject (Runtime class dictionary)
- chat_shared.ChatSQLError - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.ChatSQLError - **DECLARES_METHOD** -> chat_shared.ChatSQLError._getMessage (Runtime class dictionary)
- chat_shared.MemberAlreadyBanned - **INHERITS** -> chat_shared.ChatCommandError (Runtime class __bases__)
- chat_shared.ChatCommandNotAllowedError - **INHERITS** -> chat_shared.ChatCommandError (Runtime class __bases__)
- chat_shared.AddIgnoredError - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.AddIgnoredError - **DECLARES_METHOD** -> chat_shared.AddIgnoredError._getMessage (Runtime class dictionary)
- chat_shared.ActiveChannelsLimitReached - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.ActiveChannelsLimitReached - **DECLARES_METHOD** -> chat_shared.ActiveChannelsLimitReached._getMessage (Runtime class dictionary)
- chat_shared.ChatActionHandlers - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- chat_shared.ChatActionHandlers - **DECLARES_METHOD** -> chat_shared.ChatActionHandlers._onEntityInit (Runtime class dictionary)
- chat_shared.ChatActionHandlers - **DECLARES_METHOD** -> chat_shared.ChatActionHandlers._unsubscribeActionHandler (Runtime class dictionary)
- chat_shared.ChatActionHandlers - **DECLARES_METHOD** -> chat_shared.ChatActionHandlers._clear (Runtime class dictionary)
- chat_shared.ChatActionHandlers - **DECLARES_METHOD** -> chat_shared.ChatActionHandlers._subscribeActionHandler (Runtime class dictionary)
- chat_shared.ChatActionHandlers - **DECLARES_METHOD** -> chat_shared.ChatActionHandlers._onEntityRestore (Runtime class dictionary)
- chat_shared.ChatActionHandlers - **DECLARES_METHOD** -> chat_shared.ChatActionHandlers._getActionHandlers (Runtime class dictionary)
- chat_shared.ChatActionHandlers - **DECLARES_METHOD** -> chat_shared.ChatActionHandlers._onEntityDestroy (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- chat_shared.BaseChatCommandProcessor - **DECLARES_METHOD** -> chat_shared.BaseChatCommandProcessor._adjustTupleDataTypes (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor - **DECLARES_METHOD** -> chat_shared.BaseChatCommandProcessor.verifyParsedData (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor - **DECLARES_METHOD** -> chat_shared.BaseChatCommandProcessor._verifyTupledData (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor - **DECLARES_METHOD** -> chat_shared.BaseChatCommandProcessor.parseRawData (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor - **DECLARES_METHOD** -> chat_shared.BaseChatCommandProcessor.set_command (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor - **DECLARES_PROPERTY** -> chat_shared.BaseChatCommandProcessor._command (Runtime property descriptor)
- chat_shared.BaseChatCommandProcessor - **DECLARES_METHOD** -> chat_shared.BaseChatCommandProcessor._BaseChatCommandProcessor__verifyRawData (Runtime class dictionary)
- chat_shared.BaseChatCommandProcessor - **DECLARES_METHOD** -> chat_shared.BaseChatCommandProcessor._makeTuple (Runtime class dictionary)
- chat_shared.MemberNotModerator - **INHERITS** -> chat_shared.ChatCommandError (Runtime class __bases__)
- chat_shared.UserIgnoredError - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.UserIgnoredError - **DECLARES_METHOD** -> chat_shared.UserIgnoredError._getMessage (Runtime class dictionary)
- chat_shared.NoArgsCommandProcessor - **INHERITS** -> chat_shared.BaseChatCommandProcessor (Runtime class __bases__)
- chat_shared.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- chat_shared.IncorrectCharacter - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.IncorrectCharacter - **DECLARES_METHOD** -> chat_shared.IncorrectCharacter._getMessage (Runtime class dictionary)
- chat_shared.InviteCommandError - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.InviteCommandError - **DECLARES_METHOD** -> chat_shared.InviteCommandError._getMessage (Runtime class dictionary)
- chat_shared.UserBanCommandProcessor - **INHERITS** -> chat_shared.UserCommandProcessor (Runtime class __bases__)
- chat_shared.UserBanCommandProcessor - **DECLARES_METHOD** -> chat_shared.UserBanCommandProcessor.verifyParsedData (Runtime class dictionary)
- chat_shared.UserBanCommandProcessor - **DECLARES_METHOD** -> chat_shared.UserBanCommandProcessor._makeTuple (Runtime class dictionary)
- chat_shared.ChatBannedError - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.ChatBannedError - **DECLARES_METHOD** -> chat_shared.ChatBannedError._getMessage (Runtime class dictionary)
- chat_shared.ChatError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- chat_shared.ChatError - **DECLARES_METHOD** -> chat_shared.ChatError._getMessage (Runtime class dictionary)
- chat_shared.ChatError - **DECLARES_METHOD** -> chat_shared.ChatError._ChatError__get_message (Runtime class dictionary)
- chat_shared.ChatError - **DECLARES_PROPERTY** -> chat_shared.ChatError.message (Runtime property descriptor)
- chat_shared.ChatError - **DECLARES_PROPERTY** -> chat_shared.ChatError.response (Runtime property descriptor)
- chat_shared.ChatError - **DECLARES_PROPERTY** -> chat_shared.ChatError.messageArgs (Runtime property descriptor)
- chat_shared - **IMPORTS** -> constants (Runtime module namespace reference)
- chat_shared.UnsetMutedError - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.UnsetMutedError - **DECLARES_METHOD** -> chat_shared.UnsetMutedError._getMessage (Runtime class dictionary)
- chat_shared.CreatePrivateError - **INHERITS** -> chat_shared.ChatError (Runtime class __bases__)
- chat_shared.CreatePrivateError - **DECLARES_METHOD** -> chat_shared.CreatePrivateError._getMessage (Runtime class dictionary)
- chat_shared.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- chat_shared.Event - **DECLARES_METHOD** -> chat_shared.Event.clear (Runtime class dictionary)
- chat_shared - **IMPORTS** -> time (Runtime module namespace reference)