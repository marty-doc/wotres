# gui.battle_control.controllers.chat_cmd_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.chat_cmd_ctrl
- **Objects:** 108
- **Updated:** 2026-12-02 11:04:01

## Objects

### gui.battle_control.controllers.chat_cmd_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/chat_cmd_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "COMMAND_RESPONDING_MAPPING", 
    "CONTEXTCOMMAND", 
    "CONTEXTCOMMAND2", 
    "CTRL_MODE_NAME", 
    "ChatCommandsController", 
    "CommandMapping", 
    "DIRECT_ACTION_BATTLE_CHAT_COMMANDS", 
    "DefaultMarkerSubType", 
    "DestructibleEntity", 
    "EPIC_BATTLE_TEAM_ID", 
    "EPIC_GLOBAL_CMD_NAMES", 
    "EVENT_BUS_SCOPE", 
    "IBattleCommunicationsSettings", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "ICommendationsController", 
    "ID_TO_BASENAME", 
    "INVALID_MARKER_SUBTYPE", 
    "KB_MAPPING", 
    "KeyboardShortcutLogger", 
    "LOCATION_CMD_NAMES", 
    "MarkerType", 
    "Math", 
    "MessengerEntry", 
    "ONE_SHOT_COMMANDS_TO_REPLIES", 
    "PROHIBITED_IF_DEAD", 
    "PROHIBITED_IF_SPECTATOR", 
    "PROTO_TYPE", 
    "ReplyState", 
    "TARGET_CMD_NAMES", 
    "TARGET_TYPE_TRANSLATION_MAPPING", 
    "Vehicle", 
    "_COMMAND_NAME_TRANSFORM_MARKER_TYPE", 
    "_logger", 
    "absolute_import", 
    "aih_global_binding", 
    "avatar_getter", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "getAimedAtPositionWithinBorders", 
    "getWorldRayAndPoint", 
    "isPlayerAvatar", 
    "logging", 
    "math", 
    "proto_getter", 
    "viewitems", 
    "weakref"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.BATTLE_CHAT_COMMAND_NAMES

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 80, 
  "attribute_names": [
    "AIMING_SOUNDS_CTRL", 
    "AMMO", 
    "ANONYMIZER_FAKES", 
    "APPEARANCE_CACHE_CTRL", 
    "AREA_MARKER", 
    "ARENA_BORDER", 
    "ARENA_LOAD_PROGRESS", 
    "ARENA_PERIOD", 
    "ARMOR_FLASHLIGHT", 
    "AUTO_SHOOT_CTRL", 
    "AVATAR_PRIVATE_STATS", 
    "BATTLE_FIELD_CTRL", 
    "BATTLE_HINTS", 
    "BATTLE_NOTIFIER", 
    "BATTLE_SPAM_CTRL", 
    "BR_VOIP_CTRL", 
    "CALLOUT", 
    "CHAT_COMMANDS", 
    "COMMENDATIONS_MESSAGES_CTRL", 
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "CROSSHAIR", 
    "DEATHZONES", 
    "DEATH_SCREEN_CTRL", 
    "DEBUG", 
    "DOG_TAGS", 
    "DRR_SCALE", 
    "DYN_SQUADS", 
    "EPIC_MISSIONS", 
    "EQUIPMENTS", 
    "FEEDBACK", 
    "FLAG_NOTS", 
    "GAME_MESSAGES_PANEL", 
    "GAME_NOTIFICATIONS", 
    "GAME_RESTRICTIONS_MESSAGES", 
    "GUI", 
    "HIT_DIRECTION", 
    "INGAME_HELP_CTRL", 
    "KILL_CAM_CTRL", 
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "MAPS", 
    "MAP_ZONES_CONTROLLER", 
    "MESSAGES", 
    "MOD", 
    "OBSERVED_VEHICLE_STATE", 
    "OPTIONAL_DEVICES", 
    "OVERRIDE_SETTINGS", 
    "PERKS", 
    "PERSONAL_DEATH_ZONES_GUI_CTRL", 
    "PERSONAL_EFFICIENCY", 
    "PLAYER_GAME_MODE_DATA", 
    "POINTS_OF_INTEREST_CTRL", 
    "PREBATTLE_HIGHLIGHTS", 
    "PREBATTLE_SETUPS_CTRL", 
    "PREBATTLE_SETUP_CTRL", 
    "PREFAB_EFFECTS_AVAILABILITY_CTRL", 
    "PROGRESSION_CTRL", 
    "PROGRESS_TIMER", 
    "QUEST_PROGRESS", 
    "RADAR_CTRL", 
    "REPAIR", 
    "RESPAWN", 
    "SHOTS_RESULT_SOUND", 
    "SOUND_PLAYERS_CTRL", 
    "SPAWN_CTRL", 
    "SPECTATOR", 
    "SPOTTING_INDICATORS_CTRL", 
    "TEAM_BASES", 
    "TEAM_HEALTH_BAR", 
    "VEHICLES_COUNT_CTRL", 
    "VEHICLES_TRACKING_CTRL", 
    "VEHICLE_PASSENGER_CTRL", 
    "VIEW_POINTS", 
    "VSE_HUD_SETTINGS_CTRL", 
    "W2GT_CTRL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.CONTEXTCOMMAND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CONTEXTCOMMAND

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.chat_cmd_ctrl.CONTEXTCOMMAND2

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CONTEXTCOMMAND2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.chat_cmd_ctrl.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_ChatCommandsController__ammo", 
    "_ChatCommandsController__arenaDP", 
    "_ChatCommandsController__feedback", 
    "_ChatCommandsController__getAimedAtVehicleOrObject", 
    "_ChatCommandsController__getReloadTime", 
    "_ChatCommandsController__isEnabled", 
    "_ChatCommandsController__isProhibitedToSendIfDeadOrObserver", 
    "_ChatCommandsController__isSPG", 
    "_ChatCommandsController__isSPGAndInStrategicOrArtyMode", 
    "_ChatCommandsController__isTargetCorrect", 
    "_ChatCommandsController__markersManager", 
    "_ChatCommandsController__onBattleCommunicationChanged", 
    "_ChatCommandsController__onMarkersManagerMarkersCreated", 
    "_ChatCommandsController__sendChatCommand", 
    "_aimOffset", 
    "_uiPlayerSatisfactionRatingLogger", 
    "battleCommunications", 
    "commendationsCtrl", 
    "getAimedAtTargetData", 
    "getControllerID", 
    "getReplyStateForTargetIDAndMarkerType", 
    "handleChatCommand", 
    "handleContexChatCommand", 
    "isTargetAllyCommittedToMe", 
    "proto", 
    "sendAdvancedPositionPing", 
    "sendAttentionToObjective", 
    "sendAttentionToPosition3D", 
    "sendCancelReplyChatCommand", 
    "sendClearChatCommandsFromTarget", 
    "sendCommand", 
    "sendCommandToBase", 
    "sendEpicGlobalCommand", 
    "sendReloadingCommand", 
    "sendReplyChatCommand", 
    "sendTargetedCommand", 
    "sessionProvider", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getAimedAtVehicleOrObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isProhibitedToSendIfDeadOrObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPG

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPGAndInStrategicOrArtyMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isTargetCorrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onBattleCommunicationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onMarkersManagerMarkersCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__sendChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getAimedAtTargetData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getReplyStateForTargetIDAndMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleChatCommand

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.isTargetAllyCommittedToMe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAdvancedPositionPing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToObjective

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToPosition3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCancelReplyChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendClearChatCommandsFromTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmdName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommandToBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendEpicGlobalCommand

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReloadingCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReplyChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendTargetedCommand

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.DefaultMarkerSubType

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.chat_cmd_ctrl.DefaultMarkerSubType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.DefaultMarkerSubType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.chat_cmd_ctrl.EPIC_BATTLE_TEAM_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "TEAM_ATTACKER", 
    "TEAM_DEFENDER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.EVENT_BUS_SCOPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "fini", 
    "init", 
    "isEnabled", 
    "onChanged", 
    "showBaseMarkers", 
    "showCalloutMessages", 
    "showCommendationsFeedbackOnReceive", 
    "showInPlayerList", 
    "showLocationMarkers", 
    "showStickyMarkers"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showBaseMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showCalloutMessages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Equipment and Consumables

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showInPlayerList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showLocationMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showStickyMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getControllerID", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "isCommendationsEnabled", 
    "isLiveTagsEnabled", 
    "onSettingsChanged"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController.isCommendationsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController.isLiveTagsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.INVALID_MARKER_SUBTYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.chat_cmd_ctrl.KeyboardShortcutLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_sessionProvider", 
    "logKeyboardShortcutAction"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Controls and Input, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.KeyboardShortcutLogger.logKeyboardShortcutAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.KeyboardShortcutLogger"
}

**Additional Topics:** Controls and Input, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.chat_cmd_ctrl.MarkerType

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.chat_cmd_ctrl.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.MarkerType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.chat_cmd_ctrl.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.MarkerType"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.chat_cmd_ctrl.PROTO_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ReplyState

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.ReplyState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.ReplyState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.battle_control.controllers.chat_cmd_ctrl.getAimedAtPositionWithinBorders

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (aimOffsetX, aimOffsetY)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.getWorldRayAndPoint

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (x, y)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.isPlayerAvatar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.proto_getter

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.proto_getter.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.chat_cmd_ctrl.proto_getter"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.chat_cmd_ctrl.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Social Features and Communication

## Relationships

- gui.battle_control.controllers.chat_cmd_ctrl.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.EPIC_BATTLE_TEAM_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.MarkerType - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.MarkerType._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.MarkerType - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.MarkerType.getEnumValueByName (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> Vehicle (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> DestructibleEntity (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl.KeyboardShortcutLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.KeyboardShortcutLogger - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.KeyboardShortcutLogger.logKeyboardShortcutAction (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getReplyStateForTargetIDAndMarkerType (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendClearChatCommandsFromTarget (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReloadingCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendEpicGlobalCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPG (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToPosition3D (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getReloadTime (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToObjective (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__sendChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCancelReplyChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPGAndInStrategicOrArtyMode (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReplyChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getAimedAtTargetData (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onBattleCommunicationChanged (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommandToBase (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.isTargetAllyCommittedToMe (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAdvancedPositionPing (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getAimedAtVehicleOrObject (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isProhibitedToSendIfDeadOrObserver (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendTargetedCommand (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isTargetCorrect (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onMarkersManagerMarkersCreated (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> math (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl.ReplyState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.ReplyState - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.ReplyState._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.PROTO_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.init (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl.DefaultMarkerSubType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.DefaultMarkerSubType - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.DefaultMarkerSubType._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> AvatarInputHandler.aih_global_binding (Runtime module namespace reference)
- gui.battle_control.controllers.chat_cmd_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.proto_getter - **INHERITS** -> messenger.proto._proto_type_getter (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.proto_getter - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.proto_getter.get (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.chat_cmd_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.chat_cmd_ctrl.IBattleController.stopControl (Runtime class dictionary)