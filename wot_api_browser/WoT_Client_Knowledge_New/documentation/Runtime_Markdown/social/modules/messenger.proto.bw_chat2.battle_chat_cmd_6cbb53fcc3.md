# messenger.proto.bw_chat2.battle_chat_cmd

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Social Features and Communication
- **Identifier:** REPL://module/messenger.proto.bw_chat2.battle_chat_cmd
- **Objects:** 221
- **Updated:** 2026-12-02 11:21:56

## Objects

### messenger.proto.bw_chat2.battle_chat_cmd

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/proto/bw_chat2/battle_chat_cmd.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "AUTOCOMMIT_COMMAND_NAMES", 
    "BASE_CMD_NAMES", 
    "BATTLE_CHANNEL", 
    "BATTLE_CHAT_COMMANDS", 
    "BATTLE_CHAT_COMMANDS_BY_NAMES", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BattleCommandFactory", 
    "CommendationsState", 
    "EPIC_GLOBAL_CMD_NAMES", 
    "IBattleCommandFactory", 
    "IBattleSessionProvider", 
    "LOCATION_CMD_NAMES", 
    "LOG_ERROR", 
    "Math", 
    "OBJECTIVE_CMD_NAMES", 
    "OutChatCommand", 
    "PROTO_TYPE", 
    "R", 
    "ReceivedBattleChatCommand", 
    "TARGETED_VEHICLE_CMD_NAMES", 
    "TARGET_CMD_NAMES", 
    "TARGET_POINT_CMD_NAMES", 
    "TYPE_CHECKING", 
    "_ACTIONS", 
    "_AUTOCOMMIT_COMMAND_IDS", 
    "_BASE_CMD_IDS", 
    "_BASE_COMMAND_IDS", 
    "_CANCEL_REPLY_ID", 
    "_CLEAR_CHAT_COMMANDS_ID", 
    "_ENEMY_TARGET_CMD_IDS", 
    "_ENEMY_TARGET_CMD_NAMES", 
    "_GLOBAL_MESSAGE_IDS", 
    "_LOCATION_COMMAND_IDS", 
    "_MINIMAP_CMD_IDS", 
    "_MINIMAP_CMD_NAMES", 
    "_MUTED_MESSAGE_IDS", 
    "_MUTE_MESSAGE_NAMES", 
    "_OBJECTIVE_CMD_IDS", 
    "_OutCmdDecorator", 
    "_PRIVATE_CMD_IDS", 
    "_PRIVATE_CMD_NAMES", 
    "_PUBLIC_CMD_IDS", 
    "_PUBLIC_CMD_NAMES", 
    "_REPLY_ID", 
    "_ReceivedCmdDecorator", 
    "_SHOW_MARKER_CMD_IDS", 
    "_SHOW_MARKER_CMD_NAMES", 
    "_SPG_AIM_CMD_IDS", 
    "_SPG_AIM_CMD_NAMES", 
    "_SUPPORTING_ALLY_ID", 
    "_TARGETED_CMD_IDS", 
    "_TARGET_POINT_IDS", 
    "_TEMPORARY_STICKY_IDS", 
    "_TEMPORARY_STICKY_NAMES", 
    "_VEHICLE_COMMAND_IDS", 
    "_VEHICLE_COMMAND_NAMES", 
    "absolute_import", 
    "backport", 
    "cmd", 
    "cmdID", 
    "cmdName", 
    "dependency", 
    "escapeSmileys", 
    "g_settings", 
    "getClientID4BattleChannel", 
    "messageArgs", 
    "struct", 
    "unicode"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ALL", 
    "COMMON", 
    "NAMES", 
    "REQUIRED", 
    "SQUAD", 
    "TEAM", 
    "_ITEM", 
    "isInitialized"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL._ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

_ITEM(initFlag, name, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL.isInitialized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHAT_COMMAND_NAMES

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

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "create4Reload", 
    "createByAction", 
    "createByBaseIndexAndName", 
    "createByGlobalMsgName", 
    "createByName", 
    "createByNameTarget", 
    "createByObjectiveIndex", 
    "createByPosition", 
    "createCancelReplyByName", 
    "createClearChatCommandsFromTarget", 
    "createReplyByName", 
    "createSPGAimTargetCommand", 
    "getEnemyTargetCommandsIDs"
  ], 
  "bases": [
    "messenger.proto.interfaces.IBattleCommandFactory"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.create4Reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCassetteClip, timeLeft, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByBaseIndexAndName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID, commandName, baseName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByGlobalMsgName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByNameTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByObjectiveIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, isAtk, actionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createCancelReplyByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replyID, replyType, replierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createClearChatCommandsFromTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createReplyByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replyID, replyType, replierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createSPGAimTargetCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, reloadTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.getEnemyTargetCommandsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "MUTUAL", 
    "RECEIVED", 
    "SENT", 
    "UNSENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_transitionStateOnReceive", 
    "_transitionStateOnSend", 
    "_value2member_map_", 
    "canSend", 
    "isReceived", 
    "isSent", 
    "transition"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState._transitionStateOnReceive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState._transitionStateOnSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.canSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.isReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.isSent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.transition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSender)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "create4Reload", 
    "createByBaseIndexAndName", 
    "createByName", 
    "createByNameTarget", 
    "createByObjectiveIndex", 
    "createByPosition", 
    "createCancelReplyByName", 
    "createClearChatCommandsFromTarget", 
    "createReplyByName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.create4Reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCassetteClip, timeLeft, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByBaseIndexAndName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID, commandName, baseName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByNameTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByObjectiveIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, isAtk, actionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createCancelReplyByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replyID, replyType, replierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createClearChatCommandsFromTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createReplyByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replyID, replyType, replierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Controls and Input

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Security and Validation, Vehicles

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Replays and Battle Recording

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Missions and Objectives

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Vehicles

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, Vehicles

### messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, Vehicles

### messenger.proto.bw_chat2.battle_chat_cmd.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.OutChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.PROTO_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Resources and Configuration

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_getCommandSenderVehMarker", 
    "_getCommandVehMarker", 
    "_getSoundNotification", 
    "getCellIndex", 
    "getCommandText", 
    "getCommandType", 
    "getFirstTargetID", 
    "getPosition3D", 
    "getSecondTargetID", 
    "getSenderID", 
    "getSenderVehMarker", 
    "getSoundEventName", 
    "getVehMarker", 
    "getVehMarkers", 
    "hasTarget", 
    "isIgnored", 
    "isMsgOnMarker", 
    "isOnMinimap", 
    "isPrivate", 
    "isPublic", 
    "isReceiver", 
    "isSender", 
    "messageOnMarker", 
    "showMarkerForReceiver", 
    "usersStorage"
  ], 
  "bases": [
    "messenger.proto.entities._ChatCommand"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand._getCommandSenderVehMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand._getCommandVehMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand._getSoundNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getCellIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getCommandText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getCommandType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getFirstTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getPosition3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSecondTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSenderID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSenderVehMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSoundEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, useSoundNotification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Sound and Audio, Battle Logic, Equipment and Consumables, Events and Handlers

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getVehMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getVehMarkers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.hasTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isIgnored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isMsgOnMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isPrivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isPublic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.messageOnMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.showMarkerForReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD

### messenger.proto.bw_chat2.battle_chat_cmd.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._CANCEL_REPLY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

31

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._CLEAR_CHAT_COMMANDS_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

74

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_name", 
    "getCommand", 
    "getID", 
    "getProtoType", 
    "getTargetID", 
    "isEnemyTarget", 
    "isServerCommand"
  ], 
  "bases": [
    "messenger.proto.entities.OutChatCommand"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getProtoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.isEnemyTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.isServerCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._REPLY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

30

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "_LOCALE_RESOURCE", 
    "_ReceivedCmdDecorator__isSilentMode", 
    "_commandID", 
    "_getCommandSenderVehMarker", 
    "_getCommandVehMarker", 
    "_getSoundNotification", 
    "_getTarget", 
    "_handleBaseRelatedCommand", 
    "_handleHasTarget", 
    "_handleLocationRelatedCommand", 
    "_handleOnMinimap", 
    "getCellIndex", 
    "getCommandData", 
    "getCommandText", 
    "getCommendationState", 
    "getFirstTargetID", 
    "getID", 
    "getMarkedBase", 
    "getMarkedObjective", 
    "getMarkedPosition", 
    "getProtoType", 
    "getRepliedToChatCommand", 
    "getSecondTargetID", 
    "getSenderID", 
    "getSenderVehID", 
    "hasNoChatMessage", 
    "hasTarget", 
    "isAutoCommit", 
    "isBaseRelatedCommand", 
    "isCancelReply", 
    "isClearChatCommand", 
    "isEpicGlobalMessage", 
    "isInSilentMode", 
    "isLocationRelatedCommand", 
    "isMarkedObjective", 
    "isMsgOnMarker", 
    "isMuteTypeMessage", 
    "isOnMinimap", 
    "isPrivate", 
    "isPublic", 
    "isReceiver", 
    "isReply", 
    "isSPGAimCommand", 
    "isServerCommand", 
    "isTargetPointCommand", 
    "isTemporarySticky", 
    "isVehicleRelatedCommand", 
    "messageOnMarker", 
    "sessionProvider", 
    "setSilentMode", 
    "showMarkerForReceiver"
  ], 
  "bases": [
    "messenger.proto.entities.ReceivedBattleChatCommand"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._LOCALE_RESOURCE

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getCommandSenderVehMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getCommandVehMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getSoundNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleBaseRelatedCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleHasTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleLocationRelatedCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCellIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCommandData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCommandText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCommendationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getFirstTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getMarkedBase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getMarkedObjective

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getMarkedPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getProtoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getRepliedToChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getSecondTargetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getSenderID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getSenderVehID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.hasNoChatMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.hasTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isAutoCommit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isBaseRelatedCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isCancelReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isClearChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isEpicGlobalMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isInSilentMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isLocationRelatedCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isMarkedObjective

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Missions and Objectives, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isMsgOnMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isMuteTypeMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isOnMinimap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isPrivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isPublic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isSPGAimCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isServerCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isTargetPointCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isTemporarySticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Timers and Scheduling

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isVehicleRelatedCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Python API and Object Model, Vehicles

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.messageOnMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.setSilentMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.showMarkerForReceiver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Battle Interface and HUD, Python API and Object Model

### messenger.proto.bw_chat2.battle_chat_cmd._SUPPORTING_ALLY_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

76

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.cmd

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    {
      "name": "id", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "cooldownPeriod", 
      "type": "__builtin__.float"
    }, 
    {
      "name": "msgText", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "vehMarker", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "senderVehMarker", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "soundNotification", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "msgOnMarker", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "soundNotificationReply", 
      "type": "__builtin__.str"
    }
  ], 
  "class": "messenger_common_chat2.BattleChatCommand"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.cmdID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

87

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.cmdName

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

MOVE_TO_TARGET_POINT

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.escapeSmileys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.getClientID4BattleChannel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.messageArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.unicode

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

unicode(object='') -> unicode object
unicode(string[, encoding[, errors]]) -> unicode object

Create a new Unicode object from the given encoded string.
encoding defaults to the current default string encoding.
errors can be 'strict', 'replace' or 'ignore' and defaults to 'strict'.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_formatter_field_name_split", 
    "_formatter_parser", 
    "capitalize", 
    "center", 
    "count", 
    "decode", 
    "encode", 
    "endswith", 
    "expandtabs", 
    "find", 
    "format", 
    "index", 
    "isalnum", 
    "isalpha", 
    "isdecimal", 
    "isdigit", 
    "islower", 
    "isnumeric", 
    "isspace", 
    "istitle", 
    "isupper", 
    "join", 
    "ljust", 
    "lower", 
    "lstrip", 
    "partition", 
    "replace", 
    "rfind", 
    "rindex", 
    "rjust", 
    "rpartition", 
    "rsplit", 
    "rstrip", 
    "split", 
    "splitlines", 
    "startswith", 
    "strip", 
    "swapcase", 
    "title", 
    "translate", 
    "upper", 
    "zfill"
  ], 
  "bases": [
    "__builtin__.basestring"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.decode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.decode([encoding[,errors]]) -> string or unicode

Decodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeDecodeError. Other possible values are 'ignore' and 'replace'
as well as any other name registered with codecs.register_error that is
able to handle UnicodeDecodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.encode

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.encode([encoding[,errors]]) -> string or unicode

Encodes S using the codec registered for encoding. encoding defaults
to the default encoding. errors may be given to set a different error
handling scheme. Default is 'strict' meaning that encoding errors raise
a UnicodeEncodeError. Other possible values are 'ignore', 'replace' and
'xmlcharrefreplace' as well as any other name registered with
codecs.register_error that can handle UnicodeEncodeErrors.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.endswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.endswith(suffix[, start[, end]]) -> bool

Return True if S ends with the specified suffix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
suffix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.find

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.find(sub [,start [,end]]) -> int

Return the lowest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.istitle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.istitle() -> bool

Return True if S is a titlecased string and there is at least one
character in S, i.e. upper- and titlecase characters may only
follow uncased characters and lowercase characters only cased ones.
Return False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.rfind

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rfind(sub [,start [,end]]) -> int

Return the highest index in S where substring sub is found,
such that sub is contained within S[start:end].  Optional
arguments start and end are interpreted as in slice notation.

Return -1 on failure.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.rsplit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rsplit([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string, starting at the end of the string and
working to the front.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified, any whitespace string
is a separator.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.split

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.split([sep [,maxsplit]]) -> list of strings

Return a list of the words in S, using sep as the
delimiter string.  If maxsplit is given, at most maxsplit
splits are done. If sep is not specified or is None, any
whitespace string is a separator and empty strings are
removed from the result.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.startswith

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.startswith(prefix[, start[, end]]) -> bool

Return True if S starts with the specified prefix, False otherwise.
With optional start, test S beginning at that position.
With optional end, stop comparing S at that position.
prefix can also be a tuple of strings to try.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.strip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.strip([chars]) -> unicode

Return a copy of the string S with leading and trailing
whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.translate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.translate(table) -> unicode

Return a copy of the string S, where all characters have been mapped
through the given translation table, which must be a mapping of
Unicode ordinals to Unicode ordinals, Unicode strings or None.
Unmapped characters are left untouched. Characters mapped to None
are deleted.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Localization and Text, Battle Logic, Equipment and Consumables

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### messenger.proto.bw_chat2.battle_chat_cmd.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.proto.bw_chat2.battle_chat_cmd.unicode"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

## Relationships

- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState._member_type_ (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.canSend (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.isReceived (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.isSent (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState._transitionStateOnSend (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState.transition (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.CommendationsState._transitionStateOnReceive (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.upper (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.isnumeric (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.startswith (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.lstrip (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.rpartition (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.replace (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.isdigit (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.endswith (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.splitlines (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.expandtabs (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.strip (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.ljust (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.isdecimal (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.rjust (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.isalnum (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.rindex (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.capitalize (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.format (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.find (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.decode (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.isalpha (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.split (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.rstrip (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode._formatter_parser (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.translate (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.istitle (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.index (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.swapcase (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.islower (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.zfill (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.rsplit (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.encode (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.count (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.lower (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.join (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.center (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.partition (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.rfind (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.isspace (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode._formatter_field_name_split (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.title (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.unicode - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.unicode.isupper (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator - **INHERITS** -> messenger.proto.entities.OutChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.isServerCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.getTargetID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._OutCmdDecorator.isEnemyTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.OutChatCommand - **INHERITS** -> messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByBaseIndexAndName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByObjectiveIndex (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createClearChatCommandsFromTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.create4Reload (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByPosition (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createCancelReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleCommandFactory.createByNameTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd - **IMPORTS** -> Math (Runtime module namespace reference)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.dynamic (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.battleCache (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.start (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.exit (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.stop (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.shared (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.invitations (Runtime property descriptor)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.getCtx (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **INHERITS** -> messenger.proto.entities._ChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isOnMinimap (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getCommandText (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSenderVehMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isPublic (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSecondTargetID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isMsgOnMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getCommandType (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.hasTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isSender (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand._getCommandVehMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isPrivate (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isReceiver (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSoundEventName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getVehMarkers (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getFirstTargetID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.isIgnored (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getPosition3D (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand._getCommandSenderVehMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.messageOnMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getCellIndex (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand._getSoundNotification (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getSenderID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.showMarkerForReceiver (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.ReceivedBattleChatCommand.getVehMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **INHERITS** -> messenger.proto.entities.ReceivedBattleChatCommand (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.hasNoChatMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleLocationRelatedCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCommandText (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isMsgOnMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleBaseRelatedCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getSenderVehID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.setSilentMode (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.hasTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isInSilentMode (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleHasTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._handleOnMinimap (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isBaseRelatedCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isTemporarySticky (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isSPGAimCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getMarkedPosition (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isCancelReply (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isServerCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getCommandSenderVehMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isLocationRelatedCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isReply (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isPrivate (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getProtoType (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getSenderID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getRepliedToChatCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isOnMinimap (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.showMarkerForReceiver (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getMarkedObjective (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCommandData (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isPublic (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._LOCALE_RESOURCE (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getSecondTargetID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isClearChatCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCellIndex (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getCommandVehMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isReceiver (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getMarkedBase (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isVehicleRelatedCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getCommendationState (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.getFirstTargetID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isMuteTypeMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isAutoCommit (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isMarkedObjective (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.messageOnMarker (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator._getSoundNotification (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isEpicGlobalMessage (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ReceivedCmdDecorator.isTargetPointCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.getActionName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isUnitChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd._ACTIONS.isBattleChatAction (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd - **IMPORTS** -> struct (Runtime module namespace reference)
- messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL.isInitialized (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHANNEL._ITEM (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **INHERITS** -> messenger.proto.interfaces.IBattleCommandFactory (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByGlobalMsgName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByObjectiveIndex (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createSPGAimTargetCommand (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByBaseIndexAndName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.getEnemyTargetCommandsIDs (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createClearChatCommandsFromTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.create4Reload (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByPosition (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createCancelReplyByName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByName (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByNameTarget (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory - **DECLARES_METHOD** -> messenger.proto.bw_chat2.battle_chat_cmd.BattleCommandFactory.createByAction (Runtime class dictionary)
- messenger.proto.bw_chat2.battle_chat_cmd - **EXPOSES_RUNTIME_INSTANCE** -> messenger_common_chat2.BattleChatCommand (Instance found in module global namespace)
- messenger.proto.bw_chat2.battle_chat_cmd.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.proto.bw_chat2.battle_chat_cmd - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)