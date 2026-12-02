# messenger_common_chat2

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Social Features and Communication
- **Identifier:** REPL://module/messenger_common_chat2
- **Objects:** 113
- **Updated:** 2026-12-02 11:22:04

## Objects

### messenger_common_chat2

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/messenger_common_chat2.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 63, 
  "attribute_names": [
    "ADMIN_CHAT_COMMANDS", 
    "ADMIN_CHAT_COMMANDS_BY_NAMES", 
    "AdminChatCommand", 
    "BATTLE_CHAT_COMMANDS", 
    "BATTLE_CHAT_COMMANDS_BY_NAMES", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_CMD_COOLDOWN_ALLOWED_MARGIN", 
    "BattleChatCmdGameModeCoolDownData", 
    "BattleChatCommand", 
    "CHAT_COMMANDS_THAT_IGNORE_COOLDOWNS", 
    "CHAT_COMMAND_COOLDOWN_TYPE_IDS", 
    "COOLDOWN_SETTING_NAMES", 
    "ChatCommandBlockedData", 
    "DEFAULT_SPAM_PROTECTION_SETTING", 
    "EMPTY_ARGS", 
    "ExtBattleChatCommand", 
    "GENERIC_MESSENGER_ARGS", 
    "IS_CHINA", 
    "IS_CLIENT", 
    "MESSENGER_ACTION_IDS", 
    "MESSENGER_ERRORS", 
    "MESSENGER_LIMITS", 
    "MUC_SERVICE_TYPE", 
    "MUC_SERVICE_TYPES", 
    "RESPONSE_MESSENGER_ACTION_IDS", 
    "Template", 
    "UNIT_CHAT_COMMANDS", 
    "UNIT_CHAT_COMMANDS_BY_NAMES", 
    "UnitChatCommand", 
    "VOIP_CREDS_MODE_CHANNEL_REFRESH", 
    "VOIP_CREDS_MODE_DEFAULT", 
    "_ATTENTION_TO_COMMAND_COOLDOWN_DURATION", 
    "_COOLDOWN_OFFSET", 
    "_INITIAL_DEFAULT_BATTLE_CHAT_COOLDOWN_DURATION", 
    "_MAX_ATTENTION_TO_CHAT_COMMANDS_WITHIN_TIMEFRAME", 
    "_MAX_ATTENTION_TO_PER_TEAM", 
    "_MESSENGER_ACTION_NAMES", 
    "_MESSENGER_ERROR_NAMES", 
    "_OTHER_BATTLE_CHAT_CMD_COOLDOWN_DURATION", 
    "_REACTIONAL_CHAT_CMD_COOLDOWN_DURATION", 
    "_SAME_BATTLE_CHAT_CMD_COOLDOWN_DURATION", 
    "_SAME_PRIVATE_BATTLE_CHAT_CMD_COOLDOWN_DURATION", 
    "_SAME_TARGET_PERSONAL_BATTLE_CHAT_CMD_COOLDOWN_DURATION", 
    "_SHORT_BATTLE_CHAT_COOLDOWN_DURATION", 
    "_TEAM_BATTLE_CHAT_CMD_COOLDOWN_DURATION", 
    "_TIMEFRAME_FOR_ATTENTION_TO_STORAGE", 
    "_g_id", 
    "_makeID", 
    "absolute_import", 
    "addBattleChatCommand", 
    "addCoolDowns", 
    "areSenderCooldownsActive", 
    "canResolveMucRoomsOfService", 
    "decimal_round", 
    "messageArgs", 
    "namedtuple", 
    "resolveMucRoomsOfService"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.AdminChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

AdminChatCommand(id, name, timeout)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "id", 
    "name", 
    "timeout"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### messenger_common_chat2.AdminChatCommand._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.AdminChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.AdminChatCommand._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new AdminChatCommand object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.AdminChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.AdminChatCommand._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new AdminChatCommand object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.AdminChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.AdminChatCommand.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.AdminChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.AdminChatCommand.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.AdminChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.AdminChatCommand.timeout

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.AdminChatCommand"
}

**Additional Topics:** Equipment and Consumables, Timers and Scheduling

### messenger_common_chat2.BATTLE_CHAT_COMMAND_NAMES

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.BATTLE_CMD_COOLDOWN_ALLOWED_MARGIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BattleChatCmdGameModeCoolDownData(teamChatCmdCooldown, sameChatCmdCooldown, sameTargetChatCmdCooldown, otherChatCmdCooldown, attentionToTeamLimit, attentionToTimeframeLimit, timeframeToAttentionCmds)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "attentionToTeamLimit", 
    "attentionToTimeframeLimit", 
    "otherChatCmdCooldown", 
    "sameChatCmdCooldown", 
    "sameTargetChatCmdCooldown", 
    "teamChatCmdCooldown", 
    "timeframeToAttentionCmds"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleChatCmdGameModeCoolDownData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleChatCmdGameModeCoolDownData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.attentionToTeamLimit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.attentionToTimeframeLimit

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.otherChatCmdCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.sameChatCmdCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.sameTargetChatCmdCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.teamChatCmdCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCmdGameModeCoolDownData.timeframeToAttentionCmds

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

**Additional Topics:** Battle Modes and Scenarios, Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

BattleChatCommand(id, name, cooldownPeriod, msgText, vehMarker, senderVehMarker, soundNotification, msgOnMarker, soundNotificationReply)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cooldownPeriod", 
    "id", 
    "msgOnMarker", 
    "msgText", 
    "name", 
    "senderVehMarker", 
    "soundNotification", 
    "soundNotificationReply", 
    "vehMarker"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger_common_chat2.BattleChatCommand._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCommand._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new BattleChatCommand object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCommand._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new BattleChatCommand object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCommand.cooldownPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCommand.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCommand.msgOnMarker

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger_common_chat2.BattleChatCommand.msgText

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger_common_chat2.BattleChatCommand.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.BattleChatCommand.senderVehMarker

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger_common_chat2.BattleChatCommand.soundNotification

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

### messenger_common_chat2.BattleChatCommand.soundNotificationReply

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

### messenger_common_chat2.BattleChatCommand.vehMarker

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.BattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger_common_chat2.CHAT_COMMAND_COOLDOWN_TYPE_IDS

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

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.ChatCommandBlockedData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ChatCommandBlockedData(reqID, cmdID, cooldownType, cooldownEnd, targetID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cmdID", 
    "cooldownEnd", 
    "cooldownType", 
    "reqID", 
    "targetID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.ChatCommandBlockedData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.ChatCommandBlockedData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ChatCommandBlockedData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.ChatCommandBlockedData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ChatCommandBlockedData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.ChatCommandBlockedData.cmdID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.ChatCommandBlockedData.cooldownEnd

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.ChatCommandBlockedData.cooldownType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.ChatCommandBlockedData.reqID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.ChatCommandBlockedData.targetID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ChatCommandBlockedData"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.DEFAULT_SPAM_PROTECTION_SETTING

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    {
      "name": "teamChatCmdCooldown", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "sameChatCmdCooldown", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "sameTargetChatCmdCooldown", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "otherChatCmdCooldown", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "attentionToTeamLimit", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "attentionToTimeframeLimit", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "timeframeToAttentionCmds", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "messenger_common_chat2.BattleChatCmdGameModeCoolDownData"
}

**Additional Topics:** Armor and Protection, Equipment and Consumables

### messenger_common_chat2.ExtBattleChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ExtBattleChatCommand(name, markerType, cooldownPeriod, processorType, msgText, vehMarker, senderVehMarker, soundNotification, msgOnMarker, soundNotificationReply)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cooldownPeriod", 
    "markerType", 
    "msgOnMarker", 
    "msgText", 
    "name", 
    "processorType", 
    "senderVehMarker", 
    "soundNotification", 
    "soundNotificationReply", 
    "vehMarker"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### messenger_common_chat2.ExtBattleChatCommand._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.ExtBattleChatCommand._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ExtBattleChatCommand object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.ExtBattleChatCommand._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ExtBattleChatCommand object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.ExtBattleChatCommand.cooldownPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.ExtBattleChatCommand.markerType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger_common_chat2.ExtBattleChatCommand.msgOnMarker

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger_common_chat2.ExtBattleChatCommand.msgText

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger_common_chat2.ExtBattleChatCommand.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.ExtBattleChatCommand.processorType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Platform and System Integration

### messenger_common_chat2.ExtBattleChatCommand.senderVehMarker

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger_common_chat2.ExtBattleChatCommand.soundNotification

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

### messenger_common_chat2.ExtBattleChatCommand.soundNotificationReply

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

### messenger_common_chat2.ExtBattleChatCommand.vehMarker

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.ExtBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger_common_chat2.GENERIC_MESSENGER_ARGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "FLOAT_ARG_1", 
    "INT32_ARG_1", 
    "INT64_ARG_1", 
    "INT8_ARG_1", 
    "STR_ARG_1", 
    "STR_ARG_2", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.GENERIC_MESSENGER_ARGS._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.GENERIC_MESSENGER_ARGS"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.IS_CHINA

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.IS_CLIENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger_common_chat2.MESSENGER_ACTION_IDS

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

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.MESSENGER_ACTION_IDS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.MESSENGER_ACTION_IDS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.MESSENGER_ACTION_IDS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.MESSENGER_ACTION_IDS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.MESSENGER_ACTION_IDS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.MESSENGER_ACTION_IDS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### messenger_common_chat2.MESSENGER_ACTION_IDS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.MESSENGER_ACTION_IDS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.MESSENGER_ACTION_IDS"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.MESSENGER_ERRORS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CANNOT_BAN_ONESELF", 
    "COMMAND_IN_TEAM_COOLDOWN", 
    "CUSTOM_ERROR_ID", 
    "GENERIC_ERROR", 
    "IN_CHAT_BAN", 
    "IN_COOLDOWN", 
    "IS_BUSY", 
    "NOT_ALLOWED", 
    "NOT_READY", 
    "NO_ERROR", 
    "USER_NOT_FOUND", 
    "WRONG_ARGS", 
    "getErrorName"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.MESSENGER_ERRORS.getErrorName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (errorCode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.MESSENGER_ERRORS"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.MESSENGER_LIMITS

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

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.MUC_SERVICE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CLAN", 
    "STANDARD", 
    "USER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.Template

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_invalid", 
    "delimiter", 
    "idpattern", 
    "pattern", 
    "safe_substitute", 
    "substitute"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.Template._invalid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.Template"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.Template.safe_substitute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kws)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.Template"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.Template.substitute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kws)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.Template"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.UnitChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

UnitChatCommand(id, name, cooldownPeriod, msgText)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "cooldownPeriod", 
    "id", 
    "msgText", 
    "name"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger_common_chat2.UnitChatCommand._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.UnitChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.UnitChatCommand._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new UnitChatCommand object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.UnitChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.UnitChatCommand._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new UnitChatCommand object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger_common_chat2.UnitChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.UnitChatCommand.cooldownPeriod

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.UnitChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.UnitChatCommand.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.UnitChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.UnitChatCommand.msgText

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.UnitChatCommand"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### messenger_common_chat2.UnitChatCommand.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger_common_chat2.UnitChatCommand"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.VOIP_CREDS_MODE_CHANNEL_REFRESH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### messenger_common_chat2.VOIP_CREDS_MODE_DEFAULT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### messenger_common_chat2._ATTENTION_TO_COMMAND_COOLDOWN_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2._COOLDOWN_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2._INITIAL_DEFAULT_BATTLE_CHAT_COOLDOWN_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2._MAX_ATTENTION_TO_CHAT_COMMANDS_WITHIN_TIMEFRAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2._MAX_ATTENTION_TO_PER_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2._OTHER_BATTLE_CHAT_CMD_COOLDOWN_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2._REACTIONAL_CHAT_CMD_COOLDOWN_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2._SAME_BATTLE_CHAT_CMD_COOLDOWN_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2._SAME_PRIVATE_BATTLE_CHAT_CMD_COOLDOWN_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2._SAME_TARGET_PERSONAL_BATTLE_CHAT_CMD_COOLDOWN_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2._SHORT_BATTLE_CHAT_COOLDOWN_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2._TEAM_BATTLE_CHAT_CMD_COOLDOWN_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2._TIMEFRAME_FOR_ATTENTION_TO_STORAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2._g_id

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

89

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2._makeID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (start=, range=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.addBattleChatCommand

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extCommand)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger_common_chat2.addCoolDowns

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currTime, listOfCoolDownTimeData, cmdID, cmdName, cmdCooldownTime, cmdTargetID, reqID, cooldownConf)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.areSenderCooldownsActive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currTime, listOfCoolDownTimeData, cmdIDToSend, targetIDToSend)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.canResolveMucRoomsOfService

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (service)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.decimal_round

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.messageArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### messenger_common_chat2.resolveMucRoomsOfService

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (service)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- messenger_common_chat2.UnitChatCommand - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger_common_chat2.UnitChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.UnitChatCommand.msgText (Runtime property descriptor)
- messenger_common_chat2.UnitChatCommand - **DECLARES_METHOD** -> messenger_common_chat2.UnitChatCommand._make (Runtime class dictionary)
- messenger_common_chat2.UnitChatCommand - **DECLARES_METHOD** -> messenger_common_chat2.UnitChatCommand._replace (Runtime class dictionary)
- messenger_common_chat2.UnitChatCommand - **DECLARES_METHOD** -> messenger_common_chat2.UnitChatCommand._asdict (Runtime class dictionary)
- messenger_common_chat2.UnitChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.UnitChatCommand.cooldownPeriod (Runtime property descriptor)
- messenger_common_chat2.UnitChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.UnitChatCommand.id (Runtime property descriptor)
- messenger_common_chat2.UnitChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.UnitChatCommand.name (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.ExtBattleChatCommand.msgText (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_METHOD** -> messenger_common_chat2.ExtBattleChatCommand._make (Runtime class dictionary)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.ExtBattleChatCommand.soundNotificationReply (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.ExtBattleChatCommand.processorType (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_METHOD** -> messenger_common_chat2.ExtBattleChatCommand._asdict (Runtime class dictionary)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.ExtBattleChatCommand.cooldownPeriod (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.ExtBattleChatCommand.soundNotification (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.ExtBattleChatCommand.senderVehMarker (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.ExtBattleChatCommand.name (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_METHOD** -> messenger_common_chat2.ExtBattleChatCommand._replace (Runtime class dictionary)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.ExtBattleChatCommand.msgOnMarker (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.ExtBattleChatCommand.vehMarker (Runtime property descriptor)
- messenger_common_chat2.ExtBattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.ExtBattleChatCommand.markerType (Runtime property descriptor)
- messenger_common_chat2.Template - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger_common_chat2.Template - **DECLARES_METHOD** -> messenger_common_chat2.Template._invalid (Runtime class dictionary)
- messenger_common_chat2.Template - **DECLARES_METHOD** -> messenger_common_chat2.Template.safe_substitute (Runtime class dictionary)
- messenger_common_chat2.Template - **DECLARES_METHOD** -> messenger_common_chat2.Template.substitute (Runtime class dictionary)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData - **DECLARES_METHOD** -> messenger_common_chat2.BattleChatCmdGameModeCoolDownData._make (Runtime class dictionary)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCmdGameModeCoolDownData.attentionToTeamLimit (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData - **DECLARES_METHOD** -> messenger_common_chat2.BattleChatCmdGameModeCoolDownData._replace (Runtime class dictionary)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData - **DECLARES_METHOD** -> messenger_common_chat2.BattleChatCmdGameModeCoolDownData._asdict (Runtime class dictionary)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCmdGameModeCoolDownData.teamChatCmdCooldown (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCmdGameModeCoolDownData.sameChatCmdCooldown (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCmdGameModeCoolDownData.attentionToTimeframeLimit (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCmdGameModeCoolDownData.timeframeToAttentionCmds (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCmdGameModeCoolDownData.otherChatCmdCooldown (Runtime property descriptor)
- messenger_common_chat2.BattleChatCmdGameModeCoolDownData - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCmdGameModeCoolDownData.sameTargetChatCmdCooldown (Runtime property descriptor)
- messenger_common_chat2.AdminChatCommand - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger_common_chat2.AdminChatCommand - **DECLARES_METHOD** -> messenger_common_chat2.AdminChatCommand._make (Runtime class dictionary)
- messenger_common_chat2.AdminChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.AdminChatCommand.id (Runtime property descriptor)
- messenger_common_chat2.AdminChatCommand - **DECLARES_METHOD** -> messenger_common_chat2.AdminChatCommand._replace (Runtime class dictionary)
- messenger_common_chat2.AdminChatCommand - **DECLARES_METHOD** -> messenger_common_chat2.AdminChatCommand._asdict (Runtime class dictionary)
- messenger_common_chat2.AdminChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.AdminChatCommand.timeout (Runtime property descriptor)
- messenger_common_chat2.AdminChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.AdminChatCommand.name (Runtime property descriptor)
- messenger_common_chat2.GENERIC_MESSENGER_ARGS - **INHERITS** -> enum.Enum (Runtime class __bases__)
- messenger_common_chat2.GENERIC_MESSENGER_ARGS - **DECLARES_METHOD** -> messenger_common_chat2.GENERIC_MESSENGER_ARGS._member_type_ (Runtime class dictionary)
- messenger_common_chat2.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger_common_chat2.ChatCommandBlockedData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger_common_chat2.ChatCommandBlockedData - **DECLARES_METHOD** -> messenger_common_chat2.ChatCommandBlockedData._make (Runtime class dictionary)
- messenger_common_chat2.ChatCommandBlockedData - **DECLARES_METHOD** -> messenger_common_chat2.ChatCommandBlockedData._replace (Runtime class dictionary)
- messenger_common_chat2.ChatCommandBlockedData - **DECLARES_PROPERTY** -> messenger_common_chat2.ChatCommandBlockedData.cmdID (Runtime property descriptor)
- messenger_common_chat2.ChatCommandBlockedData - **DECLARES_METHOD** -> messenger_common_chat2.ChatCommandBlockedData._asdict (Runtime class dictionary)
- messenger_common_chat2.ChatCommandBlockedData - **DECLARES_PROPERTY** -> messenger_common_chat2.ChatCommandBlockedData.cooldownEnd (Runtime property descriptor)
- messenger_common_chat2.ChatCommandBlockedData - **DECLARES_PROPERTY** -> messenger_common_chat2.ChatCommandBlockedData.cooldownType (Runtime property descriptor)
- messenger_common_chat2.ChatCommandBlockedData - **DECLARES_PROPERTY** -> messenger_common_chat2.ChatCommandBlockedData.targetID (Runtime property descriptor)
- messenger_common_chat2.ChatCommandBlockedData - **DECLARES_PROPERTY** -> messenger_common_chat2.ChatCommandBlockedData.reqID (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- messenger_common_chat2.BattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCommand.msgText (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand - **DECLARES_METHOD** -> messenger_common_chat2.BattleChatCommand._make (Runtime class dictionary)
- messenger_common_chat2.BattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCommand.soundNotificationReply (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCommand.senderVehMarker (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand - **DECLARES_METHOD** -> messenger_common_chat2.BattleChatCommand._asdict (Runtime class dictionary)
- messenger_common_chat2.BattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCommand.cooldownPeriod (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCommand.soundNotification (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCommand.id (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCommand.name (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand - **DECLARES_METHOD** -> messenger_common_chat2.BattleChatCommand._replace (Runtime class dictionary)
- messenger_common_chat2.BattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCommand.msgOnMarker (Runtime property descriptor)
- messenger_common_chat2.BattleChatCommand - **DECLARES_PROPERTY** -> messenger_common_chat2.BattleChatCommand.vehMarker (Runtime property descriptor)
- messenger_common_chat2.MESSENGER_ERRORS - **DECLARES_METHOD** -> messenger_common_chat2.MESSENGER_ERRORS.getErrorName (Runtime class dictionary)
- messenger_common_chat2 - **EXPOSES_RUNTIME_INSTANCE** -> messenger_common_chat2.BattleChatCmdGameModeCoolDownData (Instance found in module global namespace)
- messenger_common_chat2.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger_common_chat2.MESSENGER_ACTION_IDS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger_common_chat2.MESSENGER_ACTION_IDS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger_common_chat2.MESSENGER_ACTION_IDS.getActionName (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger_common_chat2.MESSENGER_ACTION_IDS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger_common_chat2.MESSENGER_ACTION_IDS.isUnitChatAction (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger_common_chat2.MESSENGER_ACTION_IDS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger_common_chat2.MESSENGER_ACTION_IDS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger_common_chat2.MESSENGER_ACTION_IDS - **DECLARES_METHOD** -> messenger_common_chat2.MESSENGER_ACTION_IDS.isBattleChatAction (Runtime class dictionary)
- messenger_common_chat2.MUC_SERVICE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)