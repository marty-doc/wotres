# chat_commands_consts

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/chat_commands_consts
- **Objects:** 29
- **Updated:** 2026-12-02 10:57:58

## Objects

### chat_commands_consts

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/common/chat_commands_consts.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BLOCKING_TEAM_COMM_CHAT_COMMANDS", 
    "BattleChatCommandExtProcessorType", 
    "CHAT_COMMANDS_THAT_IGNORE_COOLDOWNS", 
    "COMMAND_RESPONDING_MAPPING", 
    "DefaultMarkerSubType", 
    "Enum", 
    "GENERIC_MESSANGER_ARG_DEFAULTS", 
    "GENERIC_MESSENGER_ARGS", 
    "GENERIC_MESSENGER_ARG_NAMES", 
    "INVALID_COMMAND_ID", 
    "INVALID_MARKER_ID", 
    "INVALID_MARKER_SUBTYPE", 
    "INVALID_TARGET_ID", 
    "INVALID_VEHICLE_POSITION", 
    "LocationMarkerSubType", 
    "MarkerType", 
    "Math", 
    "ONE_SHOT_COMMANDS_TO_REPLIES", 
    "ReplyState", 
    "_COMMAND_NAME_TRANSFORM_MARKER_TYPE", 
    "_DEFAULT_ACTIVE_COMMAND_TIME", 
    "_DEFAULT_SPG_AREA_COMMAND_TIME", 
    "_PERSONAL_MESSAGE_MUTE_DURATION", 
    "absolute_import", 
    "extendCommandMarkerTypes", 
    "getBaseTeamAndIDFromUniqueID", 
    "getUniqueTeamOrControlPointID", 
    "typing", 
    "unique"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts.BATTLE_CHAT_COMMAND_NAMES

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

### chat_commands_consts.BattleChatCommandExtProcessorType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ALLY_PLAYER", 
    "COMMENDATIONS_PLAYER", 
    "ENEMY_PLAYER", 
    "NO_PROCESS_COMMAND", 
    "TEAM_BROADCAST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Logic, Platform and System Integration, Social Features and Communication

### chat_commands_consts.BattleChatCommandExtProcessorType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_commands_consts.BattleChatCommandExtProcessorType"
}

**Additional Topics:** Battle Logic, Platform and System Integration, Social Features and Communication

### chat_commands_consts.DefaultMarkerSubType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALLY_MARKER_SUBTYPE", 
    "ENEMY_MARKER_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Interface and HUD, Social Features and Communication

### chat_commands_consts.DefaultMarkerSubType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_commands_consts.DefaultMarkerSubType"
}

**Additional Topics:** Battle Interface and HUD, Social Features and Communication

### chat_commands_consts.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_commands_consts.Enum"
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_commands_consts.Enum"
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts.GENERIC_MESSENGER_ARGS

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

**Additional Topics:** Social Features and Communication

### chat_commands_consts.GENERIC_MESSENGER_ARGS._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_commands_consts.GENERIC_MESSENGER_ARGS"
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts.INVALID_COMMAND_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts.INVALID_MARKER_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Interface and HUD, Social Features and Communication

### chat_commands_consts.INVALID_MARKER_SUBTYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Interface and HUD, Social Features and Communication

### chat_commands_consts.INVALID_TARGET_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts.LocationMarkerSubType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ATTENTION_TO_MARKER_SUBTYPE", 
    "FLAG_POINT_SUBTYPE", 
    "GOING_TO_MARKER_SUBTYPE", 
    "NAVIGATION_POINT_SUBTYPE", 
    "PREBATTLE_WAYPOINT_SUBTYPE", 
    "SHOOTING_POINT_SUBTYPE", 
    "SPG_AIM_AREA_SUBTYPE", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER_HIT", 
    "VEHICLE_SPOTPOINT_SUBTYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Interface and HUD, Social Features and Communication

### chat_commands_consts.LocationMarkerSubType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_commands_consts.LocationMarkerSubType"
}

**Additional Topics:** Battle Interface and HUD, Social Features and Communication

### chat_commands_consts.MarkerType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BASE_MARKER_TYPE", 
    "HEADQUARTER_MARKER_TYPE", 
    "INVALID_MARKER_TYPE", 
    "LOCATION_MARKER_TYPE", 
    "NON_INTERACTIVE", 
    "TARGET_POINT_MARKER_TYPE", 
    "VEHICLE_MARKER_TYPE", 
    "ZONE_MARKER_TYPE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "getEnumValueByName"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Battle Interface and HUD, Social Features and Communication

### chat_commands_consts.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_commands_consts.MarkerType"
}

**Additional Topics:** Battle Interface and HUD, Social Features and Communication

### chat_commands_consts.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_commands_consts.MarkerType"
}

**Additional Topics:** Battle Interface and HUD, Social Features and Communication

### chat_commands_consts.ReplyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "CAN_CANCEL_REPLY", 
    "CAN_CONFIRM", 
    "CAN_REPLY", 
    "CAN_RESPOND", 
    "NO_REPLY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts.ReplyState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "chat_commands_consts.ReplyState"
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts._DEFAULT_ACTIVE_COMMAND_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts._DEFAULT_SPG_AREA_COMMAND_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts._PERSONAL_MESSAGE_MUTE_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts.extendCommandMarkerTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (command)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Interface and HUD, Social Features and Communication

### chat_commands_consts.getBaseTeamAndIDFromUniqueID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts.getUniqueTeamOrControlPointID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (baseTeamID, baseID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### chat_commands_consts.unique

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (enumeration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

## Relationships

- chat_commands_consts.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- chat_commands_consts.MarkerType - **DECLARES_METHOD** -> chat_commands_consts.MarkerType._member_type_ (Runtime class dictionary)
- chat_commands_consts.MarkerType - **DECLARES_METHOD** -> chat_commands_consts.MarkerType.getEnumValueByName (Runtime class dictionary)
- chat_commands_consts.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- chat_commands_consts.Enum - **DECLARES_METHOD** -> chat_commands_consts.Enum._member_type_ (Runtime class dictionary)
- chat_commands_consts.Enum - **DECLARES_METHOD** -> chat_commands_consts.Enum._convert (Runtime class dictionary)
- chat_commands_consts.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- chat_commands_consts - **IMPORTS** -> Math (Runtime module namespace reference)
- chat_commands_consts.GENERIC_MESSENGER_ARGS - **INHERITS** -> enum.Enum (Runtime class __bases__)
- chat_commands_consts.GENERIC_MESSENGER_ARGS - **DECLARES_METHOD** -> chat_commands_consts.GENERIC_MESSENGER_ARGS._member_type_ (Runtime class dictionary)
- chat_commands_consts.DefaultMarkerSubType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- chat_commands_consts.DefaultMarkerSubType - **DECLARES_METHOD** -> chat_commands_consts.DefaultMarkerSubType._member_type_ (Runtime class dictionary)
- chat_commands_consts.BattleChatCommandExtProcessorType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- chat_commands_consts.BattleChatCommandExtProcessorType - **DECLARES_METHOD** -> chat_commands_consts.BattleChatCommandExtProcessorType._member_type_ (Runtime class dictionary)
- chat_commands_consts - **IMPORTS** -> typing (Runtime module namespace reference)
- chat_commands_consts.ReplyState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- chat_commands_consts.ReplyState - **DECLARES_METHOD** -> chat_commands_consts.ReplyState._member_type_ (Runtime class dictionary)
- chat_commands_consts.LocationMarkerSubType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- chat_commands_consts.LocationMarkerSubType - **DECLARES_METHOD** -> chat_commands_consts.LocationMarkerSubType._member_type_ (Runtime class dictionary)