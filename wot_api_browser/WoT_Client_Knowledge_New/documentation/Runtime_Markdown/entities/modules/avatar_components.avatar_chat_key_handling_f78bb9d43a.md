# avatar_components.avatar_chat_key_handling

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/avatar_components.avatar_chat_key_handling
- **Objects:** 147
- **Updated:** 2026-12-02 10:57:27

## Objects

### avatar_components.avatar_chat_key_handling

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/avatar_components/avatar_chat_key_handling.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AvatarChatKeyHandling", 
    "BATTLE_CHAT_COMMANDS_BY_NAMES", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BattleReplay", 
    "BigWorld", 
    "CallbackDelayer", 
    "CommandMapping", 
    "CommandNotificationData", 
    "EPIC_SOUND", 
    "Flock", 
    "GUI_CTRL_MODE_FLAG", 
    "IBattleCommunicationsSettings", 
    "MESSENGER_COMMAND_TYPE", 
    "MarkerType", 
    "Matrix", 
    "ONE_SHOT_COMMANDS_TO_REPLIES", 
    "Vector3", 
    "_ACTIONS", 
    "_CHAT_COMMAND_DEFINING_SOS_REPLY", 
    "_COMMAND_NAME_TRANSFORM_MARKER_TYPE", 
    "_DELAY_FOR_OPENING_RADIAL_MENU", 
    "_IS_NON_PLAYER_NOTIFICATION", 
    "_PERSONAL_MESSAGE_MUTE_DURATION", 
    "_SKIP_ON_COMMAND_RECEIVED", 
    "_TARGET_ID_IS_ENEMY_VEHICLE", 
    "_logger", 
    "absolute_import", 
    "createTranslationMatrix", 
    "dependency", 
    "g_locationPointManager", 
    "g_messengerEvents", 
    "getBaseTeamAndIDFromUniqueID", 
    "logging", 
    "namedtuple"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "_AvatarChatKeyHandling__activateHandling", 
    "_AvatarChatKeyHandling__createMatrix", 
    "_AvatarChatKeyHandling__deactivateHandling", 
    "_AvatarChatKeyHandling__drawDebugOutput", 
    "_AvatarChatKeyHandling__enableVoices", 
    "_AvatarChatKeyHandling__getAdvancedChatCommandData", 
    "_AvatarChatKeyHandling__getBaseMatrixProvider", 
    "_AvatarChatKeyHandling__getBasePosition", 
    "_AvatarChatKeyHandling__getControlPointPosition", 
    "_AvatarChatKeyHandling__getHQMatrixProvider", 
    "_AvatarChatKeyHandling__getLocationMarkerMatrixProvider", 
    "_AvatarChatKeyHandling__getMatrixProvider", 
    "_AvatarChatKeyHandling__getObjectivePosition", 
    "_AvatarChatKeyHandling__getOriginalCommandID", 
    "_AvatarChatKeyHandling__getSectorBasePosition", 
    "_AvatarChatKeyHandling__getTargetMatrixProvider", 
    "_AvatarChatKeyHandling__getVehicleIDByCmd", 
    "_AvatarChatKeyHandling__getVehicleIDForCmdSender", 
    "_AvatarChatKeyHandling__getVehicleMatrixProvider", 
    "_AvatarChatKeyHandling__isBattleRoyaleSolo", 
    "_AvatarChatKeyHandling__isEpicBattleOverviewMapScreenVisible", 
    "_AvatarChatKeyHandling__onBattleCommunicationChanged", 
    "_AvatarChatKeyHandling__onCommandReceived", 
    "_AvatarChatKeyHandling__onCommandReceivedAttentionToPositionReply", 
    "_AvatarChatKeyHandling__onCommandReceivedCancelReply", 
    "_AvatarChatKeyHandling__onCommandReceivedCommendation", 
    "_AvatarChatKeyHandling__onCommandReceivedReply", 
    "_AvatarChatKeyHandling__onCommandReceivedSupportingAlly", 
    "_AvatarChatKeyHandling__onPrivateVoiceOverBlockedReset", 
    "_AvatarChatKeyHandling__onReplyFeedbackReceived", 
    "_AvatarChatKeyHandling__onStaticMarkerAdded", 
    "_AvatarChatKeyHandling__playSoundNotification", 
    "_AvatarChatKeyHandling__playSoundNotificationOnCommandReceived", 
    "_AvatarChatKeyHandling__resetDebugOutput", 
    "_AvatarChatKeyHandling__switchSoundFXTo", 
    "battleCommunications", 
    "handleKey", 
    "onBecomeNonPlayer", 
    "onBecomePlayer", 
    "setKeyHandling"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__activateHandling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__createMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__deactivateHandling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__drawDebugOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, matrixProvider)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__enableVoices

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getAdvancedChatCommandData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getBaseMatrixProvider

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getBasePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamId, baseId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getControlPointPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getHQMatrixProvider

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getLocationMarkerMatrixProvider

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getMatrixProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getObjectivePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getOriginalCommandID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getSectorBasePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getTargetMatrixProvider

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleIDByCmd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleIDForCmdSender

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Vehicles, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleMatrixProvider

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Vehicles

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__isBattleRoyaleSolo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__isEpicBattleOverviewMapScreenVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** User Interface

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onBattleCommunicationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedAttentionToPositionReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replyToActionName, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedCancelReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandName, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedCommendation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandName, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandName, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedSupportingAlly

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandName, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onPrivateVoiceOverBlockedReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onReplyFeedbackReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierID, markerType, oldReplyCount, newReplyCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onStaticMarkerAdded

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__playSoundNotification

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Social Features and Communication, Sound and Audio, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__playSoundNotificationOnCommandReceived

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Social Features and Communication, Sound and Audio, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__resetDebugOutput

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__switchSoundFXTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.onBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.onBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.setKeyHandling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.BATTLE_CHAT_COMMAND_NAMES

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

### avatar_components.avatar_chat_key_handling.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.avatar_chat_key_handling.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.avatar_chat_key_handling.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.avatar_chat_key_handling.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.avatar_chat_key_handling.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### avatar_components.avatar_chat_key_handling.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.avatar_chat_key_handling.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.CallbackDelayer"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### avatar_components.avatar_chat_key_handling.CommandNotificationData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CommandNotificationData(matrixProvider, targetID)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "matrixProvider", 
    "targetID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.CommandNotificationData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.CommandNotificationData"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.CommandNotificationData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CommandNotificationData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.CommandNotificationData"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.CommandNotificationData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CommandNotificationData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.CommandNotificationData"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.CommandNotificationData.matrixProvider

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.CommandNotificationData"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.CommandNotificationData.targetID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.CommandNotificationData"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.EPIC_SOUND

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 71, 
  "attribute_names": [
    "BF_EB_AIRSTRIKE_ATK", 
    "BF_EB_AIRSTRIKE_DEF", 
    "BF_EB_AIR_STRIKE_WARNING", 
    "BF_EB_AIR_SUPPORT", 
    "BF_EB_ALL_ENEMIES_DESTROYED", 
    "BF_EB_BASE_CAPTURE_SIREN_SOUND", 
    "BF_EB_CLOSED_ZONE_ARTILLERY", 
    "BF_EB_ENTER_CLOSED_ZONE", 
    "BF_EB_ENTER_PROTECTION_ZONE", 
    "BF_EB_EQUIPMENT_SOUND_LIST", 
    "BF_EB_GENERAL", 
    "BF_EB_GLOBAL_MESSAGE", 
    "BF_EB_HQ_DESTROYED_ATK_OR_DEF", 
    "BF_EB_LANDING_ZONE_PROTECTION", 
    "BF_EB_MAIN_OBJECTIVES_ALL_DOWN", 
    "BF_EB_MAIN_OBJECTIVES_ONE_DESTROYED", 
    "BF_EB_MAIN_OBJECTIVES_ONLY_ONE_LEFT", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_ATK", 
    "BF_EB_MAIN_OBJECTIVES_REACHED_DEF", 
    "BF_EB_NEW_OBJECTIVE", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_ATK", 
    "BF_EB_OBJECTIVE_UNDER_ATTACK_DEF", 
    "BF_EB_RANK_UP", 
    "BF_EB_RECOVERY_CANCELED", 
    "BF_EB_RECOVERY_REQUESTED", 
    "BF_EB_RECOVERY_SUCCESSFUL", 
    "BF_EB_REINFORCEMENTS_ARRIVED", 
    "BF_EB_REINFORCEMENTS_CEASED", 
    "BF_EB_RETREAT_SUCCESSFUL", 
    "BF_EB_SPECIFIC_TIME", 
    "BF_EB_START_BATTLE", 
    "BF_EB_STOP_TICKING", 
    "BF_EB_TIME_OUT", 
    "BF_EB_VO_MESSAGES", 
    "BF_EB_WPN_ZONE_PROTECTION", 
    "BF_EB_ZONE_CAPTURED_ATK", 
    "BF_EB_ZONE_CAPTURED_DEF", 
    "BF_EB_ZONE_CONTESTED_ATK", 
    "BF_EB_ZONE_CONTESTED_DEF", 
    "EB_ABILITY_MINEFIELD_APPLY", 
    "EB_ABILITY_MINEFIELD_BLOCK", 
    "EB_ABILITY_MINEFIELD_HITS_TARGET", 
    "EB_ABILITY_RENOVATION_COMPLETED", 
    "EB_ABILITY_STEALTH_START", 
    "EB_ABILITY_STEALTH_STOP", 
    "EB_READY_FOR_DEPLOYMENT", 
    "EB_TANKS_UNLOCKED", 
    "EB_UI_ADD_TIME_EMERGENCE", 
    "EB_UI_CANNON_DESTRUCTION_CROSS", 
    "EB_UI_CANNON_DESTRUCTION_DISAPPEARANCE", 
    "EB_UI_CANNON_DESTRUCTION_EMERGENCE", 
    "EB_UI_REPPAIR_POINT_COMPLETED", 
    "EB_UI_REPPAIR_POINT_PROGRESS", 
    "EB_UI_REPPAIR_POINT_PROGRESS_STOP", 
    "EB_VO_RESERVE_UNLOCKED", 
    "EB_VO_RESERVE_UPGRADED", 
    "EB_VO_TANKS_UNLOCKED", 
    "EPIC_MSG_SOUNDS_ENABLED", 
    "EQUIPMENT_ACTIVATED", 
    "GAMEMODE_DEFAULT", 
    "GAMEMODE_GROUP", 
    "GAMEMODE_STATE", 
    "GUI_MAIN_AWARD", 
    "GUI_REWARD_SCREEN", 
    "HANGAR", 
    "PROGRESS_PAGE_ENTER", 
    "PROGRESS_PAGE_EXIT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.GUI_CTRL_MODE_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings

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

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showBaseMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showCalloutMessages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Equipment and Consumables

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showInPlayerList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showLocationMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showStickyMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.MESSENGER_COMMAND_TYPE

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

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling.MarkerType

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

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Social Features and Communication

### avatar_components.avatar_chat_key_handling.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.MarkerType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Social Features and Communication

### avatar_components.avatar_chat_key_handling.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.MarkerType"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "applyPoint", 
    "applyToAxis", 
    "applyToOrigin", 
    "applyV4Point", 
    "applyVector", 
    "determinant", 
    "get", 
    "getElement", 
    "invert", 
    "invertOrthonormal", 
    "isMirrored", 
    "lookAt", 
    "orthogonalProjection", 
    "perspectiveProjection", 
    "pitch", 
    "postMultiply", 
    "preMultiply", 
    "roll", 
    "scale", 
    "set", 
    "setElement", 
    "setIdentity", 
    "setRotateX", 
    "setRotateY", 
    "setRotateYPR", 
    "setRotateZ", 
    "setScale", 
    "setTranslate", 
    "setZero", 
    "translation", 
    "yaw"
  ], 
  "bases": [
    "Math.MatrixProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.applyPoint

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyPoint(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified point.  The point should be a Vector3, but will be treated as if it were a Vector4 with the fourth component being 1.0.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.applyToAxis

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToAxis(self: Math.Matrix, arg0: int) -> Vector3

This method returns the axis represented by column n in the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.applyToOrigin

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyToOrigin(self: Math.Matrix) -> Vector3

This method returns the translation of the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.applyV4Point

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyV4Point(self: Math.Matrix, arg0: Vector4) -> Vector4

This method transforms the passed in Vector4 by the matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.applyVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

applyVector(self: Math.Matrix, arg0: Vector3) -> Vector3

This method applies the matrix to the specified vector. The vector is a Vector3, and the last row of the matrix is ignored in the calculations.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.determinant

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.get

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

get(self: Math.Matrix, arg0: int, arg1: int) -> float

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.getElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getElement(self: Math.Matrix, arg0: int, arg1: int) -> float

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.invert

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invert(self: Math.Matrix) -> bool

This method sets the matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.invertOrthonormal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

invertOrthonormal(self: Math.Matrix) -> None

This method sets the orthonormal matrix to the inverse of itself.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.isMirrored

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.lookAt

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

lookAt(self: Math.Matrix, arg0: Vector3, arg1: Vector3, arg2: Vector3) -> None

This method sets the matrix to a look-at matrix, useful as a view matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** User Interface, Equipment and Consumables, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.orthogonalProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

orthogonalProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to an orthogonal projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.perspectiveProjection

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

perspectiveProjection(self: Math.Matrix, arg0: float, arg1: float, arg2: float, arg3: float) -> None

This method sets the matrix to a perspective projection matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.postMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

postMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the passed in matrix by the existing one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.preMultiply

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

preMultiply(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method multiplies the existing matrix by the passed in one.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.roll

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Matrix, arg0: Math.MatrixProvider) -> None

This method sets the matrix from a MatrixProvider.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.setElement

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setElement(self: Math.Matrix, arg0: int, arg1: int, arg2: float) -> None

This method sets the element at column, row to the third parameter.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.setIdentity

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setIdentity(self: Math.Matrix) -> None

This method sets the matrix to the identity matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

### avatar_components.avatar_chat_key_handling.Matrix.setRotateX

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateX(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the X axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.setRotateY

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateY(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Y axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.setRotateYPR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateYPR(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a rotation matrix given yaw, pitch and roll.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.setRotateZ

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setRotateZ(self: Math.Matrix, arg0: float) -> None

This method sets the matrix to a rotation matrix around the Z axis.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.setScale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setScale(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a scaling matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.setTranslate

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setTranslate(self: Math.Matrix, arg0: Vector3) -> None

This method sets the matrix to a translation matrix.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.setZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setZero(self: Math.Matrix) -> None

This method sets the matrix to all zeroes.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.translation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Matrix.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Matrix"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 54, 
  "attribute_names": [
    "angle", 
    "cross2D", 
    "distSqrTo", 
    "distTo", 
    "dot", 
    "flatDistSqrTo", 
    "flatDistTo", 
    "getVector", 
    "isReference", 
    "isZero", 
    "length", 
    "lengthSquared", 
    "list", 
    "normalise", 
    "pitch", 
    "scale", 
    "set", 
    "setPitchYaw", 
    "setVector", 
    "signedAngle", 
    "tuple", 
    "x", 
    "y", 
    "yaw", 
    "z"
  ], 
  "bases": [
    "pybind11_builtins.pybind11_object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.angle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

angle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the unsigned angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.cross2D

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

cross2D(self: Math.Vector3, arg0: Vector3) -> float

This method performs a 2D cross-product of the vector, as long as it is a Vector2 or Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Store and Purchases

### avatar_components.avatar_chat_key_handling.Vector3.distSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.distTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

distTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance to the input vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Controls and Input, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.dot

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

dot(self: Math.Vector3, arg0: Vector3) -> float

This method performs a dot-product between the Vector and the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Store and Purchases

### avatar_components.avatar_chat_key_handling.Vector3.flatDistSqrTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistSqrTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance squared between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.flatDistTo

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

flatDistTo(self: Math.Vector3, arg0: Vector3) -> float

This method returns the distance between the points on the XZ plane. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.getVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

getVector(self: Math.Vector3) -> Vector3

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.isReference

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.isZero

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

isZero(self: Math.Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.length

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.lengthSquared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.list

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

list(self: Math.Vector3) -> BW::ScriptList

This method returns a list representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.normalise

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

normalise(self: Math.Vector3) -> None

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.pitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.scale

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

scale(self: Math.Vector3, arg0: float) -> Vector3

This method scales the Vector by the given scalar.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.set

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

set(self: Math.Vector3, *args, **kwargs) -> None

This method sets the Vector to the given vector value.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.setPitchYaw

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setPitchYaw(self: Math.Vector3, arg0: float, arg1: float) -> None

This method sets the vector to be a unit vector pointing to the given pitch and yaw. It is only implemented for Vector3.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.setVector

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

setVector(self: Math.Vector3, arg0: Vector3) -> bool

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.signedAngle

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

signedAngle(self: Math.Vector3, arg0: Vector3) -> float

This method returns the signed angle between this vector and another.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.tuple

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

tuple(self: Math.Vector3) -> BW::ScriptTuple

This method returns a tuple representation of the vector.

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.x

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.y

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.yaw

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.Vector3.z

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "avatar_components.avatar_chat_key_handling.Vector3"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling._ACTIONS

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

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "avatar_components.avatar_chat_key_handling._ACTIONS"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling._DELAY_FOR_OPENING_RADIAL_MENU

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication, Timers and Scheduling

### avatar_components.avatar_chat_key_handling._IS_NON_PLAYER_NOTIFICATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

_npc

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Social Features and Communication, Equipment and Consumables, User Interface

### avatar_components.avatar_chat_key_handling._PERSONAL_MESSAGE_MUTE_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics, Social Features and Communication

### avatar_components.avatar_chat_key_handling.createTranslationMatrix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (translation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Social Features and Communication

### avatar_components.avatar_chat_key_handling.g_locationPointManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    {
      "name": "_LocationPointManager__activeLocationMarkerID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_LocationPointManager__markedAreas", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_CallbackDelayer__callbacks", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__visualisationData", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_LocationPointManager__resources", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "battleground.location_point_manager.LocationPointManager"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.getBaseTeamAndIDFromUniqueID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### avatar_components.avatar_chat_key_handling.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

## Relationships

- avatar_components.avatar_chat_key_handling - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- avatar_components.avatar_chat_key_handling.Matrix - **INHERITS** -> Math.MatrixProvider (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.preMultiply (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.perspectiveProjection (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.set (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.get (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.applyVector (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.setElement (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.setScale (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.applyToAxis (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.postMultiply (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.lookAt (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.invertOrthonormal (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Matrix.pitch (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Matrix.translation (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Matrix.yaw (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.setRotateY (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.setRotateX (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.setTranslate (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.setRotateZ (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.applyToOrigin (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.orthogonalProjection (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Matrix.scale (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.applyV4Point (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.getElement (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.setRotateYPR (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Matrix.roll (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.invert (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Matrix.determinant (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.setZero (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.applyPoint (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Matrix.isMirrored (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Matrix - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Matrix.setIdentity (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling - **EXPOSES_RUNTIME_INSTANCE** -> battleground.location_point_manager.LocationPointManager (Instance found in module global namespace)
- avatar_components.avatar_chat_key_handling.Vector3 - **INHERITS** -> pybind11_builtins.pybind11_object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.set (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.flatDistTo (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.distTo (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Vector3.pitch (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.distSqrTo (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.cross2D (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.scale (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.angle (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.setVector (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Vector3.yaw (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.getVector (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.isZero (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Vector3.lengthSquared (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.tuple (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.normalise (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.setPitchYaw (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Vector3.isReference (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Vector3.z (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.list (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.signedAngle (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.flatDistSqrTo (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Vector3.length (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Vector3.y (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.Vector3.x (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.Vector3 - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.Vector3.dot (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.CallbackDelayer - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CallbackDelayer - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.CallbackDelayer.delayCallback (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CallbackDelayer - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CallbackDelayer - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CallbackDelayer - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.CallbackDelayer.destroy (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CallbackDelayer - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.CallbackDelayer.stopCallback (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.MarkerType - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.MarkerType._member_type_ (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.MarkerType - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.MarkerType.getEnumValueByName (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling._ACTIONS - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling._ACTIONS.getActionName (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling._ACTIONS.isUnitChatAction (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling._ACTIONS - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling._ACTIONS.isBattleChatAction (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.init (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.GUI_CTRL_MODE_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling - **IMPORTS** -> logging (Runtime module namespace reference)
- avatar_components.avatar_chat_key_handling.CommandNotificationData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.CommandNotificationData - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.CommandNotificationData._make (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CommandNotificationData - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.CommandNotificationData.targetID (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.CommandNotificationData - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.CommandNotificationData._replace (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CommandNotificationData - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.CommandNotificationData._asdict (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.CommandNotificationData - **DECLARES_PROPERTY** -> avatar_components.avatar_chat_key_handling.CommandNotificationData.matrixProvider (Runtime property descriptor)
- avatar_components.avatar_chat_key_handling.MESSENGER_COMMAND_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- avatar_components.avatar_chat_key_handling.EPIC_SOUND - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onReplyFeedbackReceived (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__resetDebugOutput (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getAdvancedChatCommandData (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__isBattleRoyaleSolo (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__activateHandling (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getControlPointPosition (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceived (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getTargetMatrixProvider (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onBattleCommunicationChanged (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getObjectivePosition (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedCommendation (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleIDForCmdSender (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleMatrixProvider (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getMatrixProvider (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__switchSoundFXTo (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getHQMatrixProvider (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getSectorBasePosition (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__createMatrix (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getVehicleIDByCmd (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__playSoundNotification (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onPrivateVoiceOverBlockedReset (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onStaticMarkerAdded (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.setKeyHandling (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__playSoundNotificationOnCommandReceived (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.onBecomeNonPlayer (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__deactivateHandling (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getLocationMarkerMatrixProvider (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getOriginalCommandID (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.onBecomePlayer (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__isEpicBattleOverviewMapScreenVisible (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getBaseMatrixProvider (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__drawDebugOutput (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedReply (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__enableVoices (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedAttentionToPositionReply (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__getBasePosition (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedSupportingAlly (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling.handleKey (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling - **DECLARES_METHOD** -> avatar_components.avatar_chat_key_handling.AvatarChatKeyHandling._AvatarChatKeyHandling__onCommandReceivedCancelReply (Runtime class dictionary)
- avatar_components.avatar_chat_key_handling - **IMPORTS** -> Flock (Runtime module namespace reference)
- avatar_components.avatar_chat_key_handling - **IMPORTS** -> BigWorld (Runtime module namespace reference)