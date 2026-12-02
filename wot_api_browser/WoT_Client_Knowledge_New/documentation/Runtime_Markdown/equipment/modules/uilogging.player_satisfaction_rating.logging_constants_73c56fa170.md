# uilogging.player_satisfaction_rating.logging_constants

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/uilogging.player_satisfaction_rating.logging_constants
- **Objects:** 20
- **Updated:** 2026-12-02 11:23:15

## Objects

### uilogging.player_satisfaction_rating.logging_constants

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/player_satisfaction_rating/logging_constants.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ARENA_PERIOD_TO_KEY", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "DENUNCIATIONS", 
    "Enum", 
    "FEATURE", 
    "MIN_VIEW_TIME", 
    "NO_MIN_VIEW_TIME", 
    "POST_BATTLE_CM_ACTION_TO_PLAYER_SATISFACTION_CM_ACTION", 
    "PlayerSatisfactionRatingCMActions", 
    "PlayerSatisfactionRatingInfoKeys", 
    "PlayerSatisfactionRatingKeys", 
    "PlayerSatisfactionRatingLogActions", 
    "PlayerSatisfactionRatingRadialMenuActions", 
    "PlayerSatisfationRatingInviteSource", 
    "RADIAL_MENU_ACTIONS_TO_LOGGING_ACTIONS", 
    "USER", 
    "absolute_import"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.BATTLE_CHAT_COMMAND_NAMES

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

**Additional Topics:** Battle Logic, Logging and Diagnostics, Social Features and Communication

### uilogging.player_satisfaction_rating.logging_constants.DENUNCIATIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "APPEAL", 
    "BOT", 
    "ENEMY_ORDER", 
    "FORBIDDEN_NICK", 
    "INCORRECT_BEHAVIOR", 
    "NOT_FAIR_PLAY", 
    "ORDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.Enum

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

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.logging_constants.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.logging_constants.Enum"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

battle_rating

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.MIN_VIEW_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.NO_MIN_VIEW_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingCMActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BLACKLIST", 
    "COMMENDATION", 
    "COMPLAIN", 
    "CREATE_PLATOON", 
    "CREATE_UNIT", 
    "FRIEND_ACTION", 
    "NO_ACTION", 
    "SEND_MESSAGE", 
    "UNTRACKED_ACTION", 
    "VOICE_MESSAGES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingCMActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingCMActions"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingInfoKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARENA_ID_KEY", 
    "BATTLE_PHASE_KEY", 
    "IS_ALIVE_KEY", 
    "PHASE_TIME_KEY", 
    "PREBATTLE_ID_KEY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_GUI", 
    "COMMAND_WHEEL", 
    "CONTEXT_MENU", 
    "CREATE_PLATOON", 
    "HOT_KEY", 
    "RESPONSE", 
    "TEAM_SCORE_TAB", 
    "TEAM_VIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingKeys"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CLICK", 
    "OPENED", 
    "VIEWED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingLogActions"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingRadialMenuActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "HELP_ASKED", 
    "HELP_PROVIDE", 
    "NO_ACTION", 
    "RETREAT", 
    "THANK_YOU", 
    "UNTRACKED_ACTION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingRadialMenuActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingRadialMenuActions"
}

**Additional Topics:** Logging and Diagnostics

### uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfationRatingInviteSource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "FULL_STATS_VIEW", 
    "IN_BATTLE_GUI"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics, Social Features and Communication

### uilogging.player_satisfaction_rating.logging_constants.USER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "ADD_TO_FRIENDS", 
    "ADD_TO_IGNORED", 
    "CLAN_INFO", 
    "COPY_TO_CLIPBOARD", 
    "CREATE_BATTLE_ROYALE_SQUAD", 
    "CREATE_EVENT_SQUAD", 
    "CREATE_MAPBOX_SQUAD", 
    "CREATE_PRIVATE_CHANNEL", 
    "CREATE_SQUAD", 
    "END_REFERRAL_COMPANY", 
    "INFO", 
    "INVITE", 
    "REMOVE_FROM_FRIENDS", 
    "REMOVE_FROM_IGNORED", 
    "REQUEST_FRIENDSHIP", 
    "SEND_CLAN_INVITE", 
    "SET_MUTED", 
    "UNSET_MUTED", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Logging and Diagnostics

## Relationships

- uilogging.player_satisfaction_rating.logging_constants.DENUNCIATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingRadialMenuActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingRadialMenuActions - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingRadialMenuActions._member_type_ (Runtime class dictionary)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfationRatingInviteSource - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.Enum - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.logging_constants.Enum._member_type_ (Runtime class dictionary)
- uilogging.player_satisfaction_rating.logging_constants.Enum - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.logging_constants.Enum._convert (Runtime class dictionary)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingInfoKeys - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingKeys - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingKeys._member_type_ (Runtime class dictionary)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingCMActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingCMActions - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingCMActions._member_type_ (Runtime class dictionary)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingLogActions - **DECLARES_METHOD** -> uilogging.player_satisfaction_rating.logging_constants.PlayerSatisfactionRatingLogActions._member_type_ (Runtime class dictionary)
- uilogging.player_satisfaction_rating.logging_constants.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- uilogging.player_satisfaction_rating.logging_constants.USER - **INHERITS** -> __builtin__.object (Runtime class __bases__)