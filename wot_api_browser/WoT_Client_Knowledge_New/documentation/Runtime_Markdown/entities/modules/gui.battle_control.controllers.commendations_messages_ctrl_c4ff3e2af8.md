# gui.battle_control.controllers.commendations_messages_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.commendations_messages_ctrl
- **Objects:** 97
- **Updated:** 2026-12-02 11:04:01

## Objects

### gui.battle_control.controllers.commendations_messages_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/commendations_messages_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "ACTION_MESSAGE_TYPE", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_CTRL_ID", 
    "BattleReplay", 
    "BigWorld", 
    "ClientActionMessage", 
    "CommendationHelpers", 
    "CommendationsMessagesController", 
    "CommendationsState", 
    "IBattleCommunicationsSettings", 
    "IBattleController", 
    "IBattleSessionProvider", 
    "ICommendationsController", 
    "MESSAGE_STATE_MARKER_MAP", 
    "MESSAGE_STATE_RESOURCE_MAP", 
    "MESSENGER_COMMAND_TYPE", 
    "R", 
    "_ACTIONS", 
    "_CommendationsActionMessage", 
    "_RECIPIENT_DURATION_MS", 
    "_SENDER_DURATION_MS", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_messengerEvents", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.ACTION_MESSAGE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "COMMENDATIONS", 
    "DYN_SQUAD", 
    "ERROR", 
    "FAIRPLAY_WARNING", 
    "PLAYER", 
    "WARNING"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.BATTLE_CHAT_COMMAND_NAMES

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

### gui.battle_control.controllers.commendations_messages_ctrl.BATTLE_CTRL_ID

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getMessage", 
    "getType", 
    "setMessage"
  ], 
  "bases": [
    "messenger.proto.interfaces.IChatMessage"
  ]
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage.getMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage.setMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_CommendationsMessagesController__battleComSettings", 
    "_CommendationsMessagesController__commendationsCtrl", 
    "_CommendationsMessagesController__sessionProvider", 
    "_activateListeners", 
    "_addToChat", 
    "_canHandleCommand", 
    "_canShowFeedback", 
    "_deactivateListeners", 
    "_onCommandReceived", 
    "_onConfigChanged", 
    "getControllerID", 
    "sendCommendations", 
    "startControl", 
    "stopControl"
  ], 
  "bases": [
    "gui.battle_control.controllers.interfaces.IBattleController"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._activateListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._addToChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, resourceName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._canHandleCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._canShowFeedback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._deactivateListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._onCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._onConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.sendCommendations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, source)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState._member_type_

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
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState._transitionStateOnReceive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState._transitionStateOnSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.canSend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.isReceived

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.isSent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.transition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isSender)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showBaseMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showCalloutMessages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showInPlayerList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Resources and Configuration

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showLocationMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showStickyMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Battle Interface and HUD

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleController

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Controls and Input

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Security and Validation

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Replays and Battle Recording

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Vehicles

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Visual Effects, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController.isCommendationsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController.isLiveTagsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl.MESSENGER_COMMAND_TYPE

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.commendations_messages_ctrl.R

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

**Additional Topics:** XML and Game Configuration, Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS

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

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### gui.battle_control.controllers.commendations_messages_ctrl._CommendationsActionMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "getIconName"
  ], 
  "bases": [
    "messenger.proto.shared_messages.ClientActionMessage"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl._CommendationsActionMessage.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.commendations_messages_ctrl._CommendationsActionMessage"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl._RECIPIENT_DURATION_MS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl._SENDER_DURATION_MS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2000

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.battle_control.controllers.commendations_messages_ctrl._logger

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

## Relationships

- gui.battle_control.controllers.commendations_messages_ctrl - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.init (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.battle_control.controllers.commendations_messages_ctrl - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState._member_type_ (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.canSend (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.isReceived (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.isSent (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState._transitionStateOnSend (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState.transition (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsState._transitionStateOnReceive (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.getActionName (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isUnitChatAction (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl._ACTIONS.isBattleChatAction (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController.isLiveTagsEnabled (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.ICommendationsController.isCommendationsEnabled (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.battle_control.controllers.commendations_messages_ctrl.MESSENGER_COMMAND_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl - **IMPORTS** -> commendations_common.CommendationHelpers (Runtime module namespace reference)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._onCommandReceived (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._deactivateListeners (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.stopControl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._addToChat (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.getControllerID (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._canShowFeedback (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.sendCommendations (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._activateListeners (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._onConfigChanged (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController.startControl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.CommendationsMessagesController._canHandleCommand (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage - **INHERITS** -> messenger.proto.interfaces.IChatMessage (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage.getMessage (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage.setMessage (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.ClientActionMessage.getType (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.battle_control.controllers.commendations_messages_ctrl._CommendationsActionMessage - **INHERITS** -> messenger.proto.shared_messages.ClientActionMessage (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl._CommendationsActionMessage - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl._CommendationsActionMessage.getIconName (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.dynamic (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.battleCache (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.start (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.exit (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.stop (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.shared (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_PROPERTY** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.invitations (Runtime property descriptor)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.getCtx (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider - **DECLARES_METHOD** -> gui.battle_control.controllers.commendations_messages_ctrl.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- gui.battle_control.controllers.commendations_messages_ctrl.BATTLE_CTRL_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.ACTION_MESSAGE_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.commendations_messages_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)