# arena_components.advanced_chat_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_components.advanced_chat_component
- **Objects:** 190
- **Updated:** 2026-12-02 10:57:26

## Objects

### arena_components.advanced_chat_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/arena_components/advanced_chat_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "AUTOCOMMIT_COMMAND_NAMES", 
    "AdvancedChatCommandData", 
    "AdvancedChatComponent", 
    "BATTLE_CHAT_COMMANDS_BY_NAMES", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BattleCommandFactory", 
    "BigWorld", 
    "COMMAND_RESPONDING_MAPPING", 
    "CallbackDelayer", 
    "ChatCommandChange", 
    "ClientArenaComponent", 
    "EMPTY_CHAT_CMD_FLAG", 
    "EMPTY_STATE", 
    "Enum", 
    "IBattleCommunicationsSettings", 
    "IBattleSessionProvider", 
    "LOCATION_CMD_NAMES", 
    "MARKER_ACTION_POSITIVE", 
    "MARKER_ACTION_SUPPORTING_YOU", 
    "MESSENGER_COMMAND_TYPE", 
    "MarkerInFocus", 
    "MarkerType", 
    "MessengerEntry", 
    "ONE_SHOT_COMMANDS_TO_REPLIES", 
    "OrderedDict", 
    "PLAYER_IS_CHAT_CMD_TARGET_FLAG", 
    "ReplyState", 
    "TARGET_CHAT_CMD_FLAG", 
    "USER_ACTION_ID", 
    "VEHICLE_VIEW_STATE", 
    "_ACTIONS", 
    "_CHAT_CMD_CREATE_IF_NO_ORIGINAL_COMMAND_BASES", 
    "_CHAT_CMD_CREATE_IF_NO_ORIGINAL_COMMAND_VEHICLES", 
    "_COMMAND_NAME_TRANSFORM_MARKER_TYPE", 
    "_DEFAULT_ACTIVE_COMMAND_TIME", 
    "_DEFAULT_SPG_AREA_COMMAND_TIME", 
    "_logger", 
    "absolute_import", 
    "avatar_getter", 
    "defaultdict", 
    "dependency", 
    "first", 
    "g_locationPointManager", 
    "g_messengerEvents", 
    "g_mutedMessages", 
    "g_playerEvents", 
    "i18n", 
    "logging", 
    "messageArgs", 
    "namedtuple", 
    "partial", 
    "typing", 
    "viewitems", 
    "viewvalues"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.ARENA_BONUS_TYPE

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatCommandData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

AdvancedChatCommandData(command, commandCreatorVehID, callbackID, owners)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "callbackID", 
    "command", 
    "commandCreatorVehID", 
    "owners"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_components.advanced_chat_component.AdvancedChatCommandData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatCommandData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new AdvancedChatCommandData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatCommandData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new AdvancedChatCommandData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatCommandData.callbackID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_components.advanced_chat_component.AdvancedChatCommandData.command

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatCommandData.commandCreatorVehID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatCommandData.owners

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatCommandData"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "_addCommandToList", 
    "_addEpicBattleEventListeners", 
    "_addEventListeners", 
    "_addPositiveMarkerAboveCreator", 
    "_addReplyToCommandList", 
    "_chatCommandsUpdated", 
    "_checkTemporarySticky", 
    "_getActionMarker", 
    "_getCommandCreatorVehID", 
    "_getCorrectReplyCommandName", 
    "_getTargetIDForCommandName", 
    "_getUniqueCallbackID", 
    "_handleBaseCommand", 
    "_handleCancelReply", 
    "_handleClearChatCommands", 
    "_handleMark3DPosition", 
    "_handleObjectiveCommand", 
    "_handleRegularCommand", 
    "_handleReply", 
    "_handleServerLocationCommand", 
    "_handleTargetPointCommand", 
    "_handleVehicleCommand", 
    "_isAliveVehicle", 
    "_isLastPrebattleMarkerOwner", 
    "_isPrebattleWaypoint", 
    "_me_onBattleUserActionReceived", 
    "_notifyReplyCommandUpdate", 
    "_onArenaVehicleKilled", 
    "_onAvatarBecomeNonPlayer", 
    "_onAvatarBecomePlayer", 
    "_onAvatarReady", 
    "_onBattleCommunicationsSettingsChanged", 
    "_onCommandReceived", 
    "_onDestructibleEntityStateChanged", 
    "_onSectorBaseCaptured", 
    "_onServerCommandReceived", 
    "_onVehicleMarkerRemoved", 
    "_onVehicleStateUpdated", 
    "_removeActiveCommands", 
    "_removeActualTargetIfDestroyed", 
    "_removeCommandMarkerCB", 
    "_removeEpicBattleEventsListeners", 
    "_removeEventListenersAndClear", 
    "_removeReplyContributionFromPlayer", 
    "_setFocusedOnMarker", 
    "_setInFocusCB", 
    "_tryRemovalOfPreviousLocationCommands", 
    "_tryRemovingCommandFromMarker", 
    "activate", 
    "battleCommunications", 
    "deactivate", 
    "getCommandDataForTargetIDAndMarkerType", 
    "getReplyStateForTargetIDAndMarkerType", 
    "isTargetAllyCommittedToMe", 
    "removeActualTargetIfDestroyed", 
    "sessionProvider"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._addCommandToList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._addEpicBattleEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._addEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._addPositiveMarkerAboveCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMarkerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.AdvancedChatComponent._addReplyToCommandList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replierVehicleID, targetID, repliedToCommandID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._chatCommandsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmdMarkerType, cmdTargetID, cmdID, senderVehID, typeOfUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._checkTemporarySticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandID, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._getActionMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmdID, cmdTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.AdvancedChatComponent._getCommandCreatorVehID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._getCorrectReplyCommandName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replyActionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._getTargetIDForCommandName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._getUniqueCallbackID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_components.advanced_chat_component.AdvancedChatComponent._handleBaseCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandName, cmdCreatorID, cmdID, cmdTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._handleCancelReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._handleClearChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._handleMark3DPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandTargetID, creatorVehicleID, commandID, commandName, commandDuration, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._handleObjectiveCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandName, cmdCreatorID, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### arena_components.advanced_chat_component.AdvancedChatComponent._handleRegularCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._handleReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._handleServerLocationCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._handleTargetPointCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, senderID, commandID, cmdName, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._handleVehicleCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, senderID, commandID, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._isAliveVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._isLastPrebattleMarkerOwner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cmdMarkerType, cmdID, commandData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.AdvancedChatComponent._isPrebattleWaypoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cmdMarkerType, cmdID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._me_onBattleUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._notifyReplyCommandUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierVehicleID, commandID, oldReplyCount, newReplycount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._onAvatarBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._onBattleCommunicationsSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._onCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._onDestructibleEntityStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._onSectorBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseId, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._onServerCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._onVehicleMarkerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Battle Interface and HUD, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._removeActiveCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._removeActualTargetIfDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands, playerVehID, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._removeCommandMarkerCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, removeCommandID, removeCommandTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.AdvancedChatComponent._removeEpicBattleEventsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._removeEventListenersAndClear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.AdvancedChatComponent._removeReplyContributionFromPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replierVehID, newTargetType, newTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._setFocusedOnMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType, repliedToCommandID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.AdvancedChatComponent._setInFocusCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandID, commandTargetID, markerType, isOneShot, isTemporary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._tryRemovalOfPreviousLocationCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ucmdCreatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent._tryRemovingCommandFromMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.AdvancedChatComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent.getCommandDataForTargetIDAndMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.AdvancedChatComponent.getReplyStateForTargetIDAndMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.AdvancedChatComponent.isTargetAllyCommittedToMe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.AdvancedChatComponent.removeActualTargetIfDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.BATTLE_CHAT_COMMAND_NAMES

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory.create4Reload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isCassetteClip, timeLeft, quantity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory.createByAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory.createByBaseIndexAndName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pointID, commandName, baseName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory.createByGlobalMsgName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory.createByName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory.createByNameTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory.createByObjectiveIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idx, isAtk, actionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### arena_components.advanced_chat_component.BattleCommandFactory.createByPosition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory.createCancelReplyByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replyID, replyType, replierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory.createClearChatCommandsFromTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory.createReplyByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replyID, replyType, replierID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory.createSPGAimTargetCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, reloadTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.BattleCommandFactory.getEnemyTargetCommandsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.BattleCommandFactory"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.ChatCommandChange

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CHAT_CMD_TRIGGERED", 
    "CHAT_CMD_WAS_REMOVED", 
    "CHAT_CMD_WAS_REPLIED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.ChatCommandChange._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.ChatCommandChange"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.ClientArenaComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "addSyncDataCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component.Component"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.ClientArenaComponent.addSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_components.advanced_chat_component.ClientArenaComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_components.advanced_chat_component.ClientArenaComponent.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.ClientArenaComponent.removeSyncDataCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication

### arena_components.advanced_chat_component.ClientArenaComponent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.ClientArenaComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.EMPTY_CHAT_CMD_FLAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.EMPTY_STATE

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.Enum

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.Enum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.Enum"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleCommunicationsSettings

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

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.showBaseMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.showCalloutMessages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Entities and Components, Equipment and Consumables

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.showInPlayerList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.showLocationMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleCommunicationsSettings.showStickyMarkers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleCommunicationsSettings"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleSessionProvider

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### arena_components.advanced_chat_component.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### arena_components.advanced_chat_component.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### arena_components.advanced_chat_component.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.MARKER_ACTION_POSITIVE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

positive

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.MARKER_ACTION_SUPPORTING_YOU

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

supportingYou

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.MESSENGER_COMMAND_TYPE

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

### arena_components.advanced_chat_component.MarkerInFocus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isFocused"
  ], 
  "bases": [
    "arena_components.advanced_chat_component.MarkerInFocus"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.MarkerInFocus.isFocused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.MarkerInFocus"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.MarkerType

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.MarkerType"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.MarkerType"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.advanced_chat_component.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.OrderedDict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.PLAYER_IS_CHAT_CMD_TARGET_FLAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.ReplyState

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.ReplyState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.ReplyState"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.TARGET_CHAT_CMD_FLAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.USER_ACTION_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "FRIEND_ADDED", 
    "FRIEND_REMOVED", 
    "GROUPS_CHANGED", 
    "IGNORED_ADDED", 
    "IGNORED_REMOVED", 
    "MUTE_SET", 
    "MUTE_UNSET", 
    "NOTE_CHANGED", 
    "SUBSCRIPTION_CHANGED", 
    "TMP_IGNORED_ADDED", 
    "TMP_IGNORED_REMOVED", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.VEHICLE_VIEW_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    "ADAPTATION_HEALTH_RESTORE", 
    "AGGRESSIVE_DETECTION", 
    "ALLY_SUPPORT", 
    "AOE_HEAL", 
    "AOE_INSPIRE", 
    "AOE_ZONE", 
    "AUTO_ROTATION", 
    "BERSERK", 
    "BERSERKER", 
    "BLIZZARD_ZONE", 
    "BURNOUT", 
    "BURNOUT_UNAVAILABLE_DUE_TO_BROKEN_ENGINE", 
    "BURNOUT_WARNING", 
    "CAPTURE_BLOCKED", 
    "CLIENT_ONLY", 
    "CONCENTRATION", 
    "CORRODING_SHOT", 
    "CREW_DEACTIVATED", 
    "CRUISE_MODE", 
    "DANGER_ZONE", 
    "DEATHZONE", 
    "DEATHZONE_TIMER", 
    "DEATH_INFO", 
    "DEBUFF", 
    "DESTROYED", 
    "DESTROY_TIMER", 
    "DEVICES", 
    "DOT_EFFECT", 
    "DUAL_GUN_CHARGER", 
    "DUAL_GUN_MODE", 
    "DUAL_GUN_STATE_UPDATED", 
    "FAST_RECHARGE", 
    "FIRE", 
    "FIRE_CIRCLE", 
    "FIRE_ZONE", 
    "FOG_ZONE", 
    "GUN_RELOAD_BOOST", 
    "HEALING", 
    "HEALTH", 
    "HUNTER", 
    "ILLUMINATION_FLARE_SPOTTED", 
    "INSPIRE", 
    "JUGGERNAUT", 
    "LOOT", 
    "LS_BUFF", 
    "LS_MAX_HEALTH", 
    "MAP_DEATH_ZONE", 
    "MARCH", 
    "PERSONAL_DEATHZONE", 
    "PLAYER_INFO", 
    "POINT_OF_INTEREST_STATE", 
    "POINT_OF_INTEREST_VEHICLE_STATE", 
    "PROGRESS_CIRCLE", 
    "RAIN_ZONE", 
    "RECOVERY", 
    "REPAIRING", 
    "REPAIR_POINT", 
    "RESPAWNING", 
    "RISKY_ATTACK_BUFF", 
    "RISKY_ATTACK_HEAL", 
    "SANDSTORM_ZONE", 
    "SCC_DISABLE_SHOT", 
    "SHOT_PASSION", 
    "SIEGE_MODE", 
    "SMOKE", 
    "SMOKE_ZONE", 
    "SNIPER", 
    "SPEED", 
    "STEALTH_RADAR", 
    "STUN", 
    "SURE_SHOT", 
    "SWITCHING", 
    "TARGET_DESIGNATOR", 
    "THUNDER_STRIKE", 
    "TORNADO_ZONE", 
    "UNDER_FIRE", 
    "VEHICLE_CHANGED", 
    "WARNING_ZONE", 
    "WEATHER_ZONES"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### arena_components.advanced_chat_component._ACTIONS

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component._DEFAULT_ACTIVE_COMMAND_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component._DEFAULT_SPG_AREA_COMMAND_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

6.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component._logger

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.advanced_chat_component.defaultdict

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

defaultdict(default_factory[, ...]) --> dict with default factory

The default factory is called without arguments to produce
a new value when a key is not present, in __getitem__ only.
A defaultdict compares equal to a dict with the same items.
All remaining arguments are treated the same as if they were
passed to the dict constructor, including keyword arguments.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "copy", 
    "default_factory"
  ], 
  "bases": [
    "__builtin__.dict"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.advanced_chat_component.defaultdict.copy

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

D.copy() -> a shallow copy of D.

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.advanced_chat_component.defaultdict"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.g_locationPointManager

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### arena_components.advanced_chat_component.messageArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (int32Arg1=0, int64Arg1=0, floatArg1=0, strArg1=, strArg2=, int8Arg1=0)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.advanced_chat_component.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### arena_components.advanced_chat_component.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

## Relationships

- arena_components.advanced_chat_component.ChatCommandChange - **INHERITS** -> enum.Enum (Runtime class __bases__)
- arena_components.advanced_chat_component.ChatCommandChange - **DECLARES_METHOD** -> arena_components.advanced_chat_component.ChatCommandChange._member_type_ (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- arena_components.advanced_chat_component.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.keys (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.iteritems (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.update (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.pop (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.move_to_end (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.popitem (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.copy (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.iterkeys (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.fromkeys (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.setdefault (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.items (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.clear (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.values (Runtime class dictionary)
- arena_components.advanced_chat_component.OrderedDict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.OrderedDict.itervalues (Runtime class dictionary)
- arena_components.advanced_chat_component.VEHICLE_VIEW_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.USER_ACTION_ID - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- arena_components.advanced_chat_component.MarkerType - **DECLARES_METHOD** -> arena_components.advanced_chat_component.MarkerType._member_type_ (Runtime class dictionary)
- arena_components.advanced_chat_component.MarkerType - **DECLARES_METHOD** -> arena_components.advanced_chat_component.MarkerType.getEnumValueByName (Runtime class dictionary)
- arena_components.advanced_chat_component.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.AdvancedChatComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent.getReplyStateForTargetIDAndMarkerType (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._notifyReplyCommandUpdate (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent.activate (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._chatCommandsUpdated (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._handleTargetPointCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._isPrebattleWaypoint (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._addPositiveMarkerAboveCreator (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._onDestructibleEntityStateChanged (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._isAliveVehicle (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._removeActiveCommands (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._me_onBattleUserActionReceived (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._onSectorBaseCaptured (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._onServerCommandReceived (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._addEventListeners (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._getCommandCreatorVehID (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._onAvatarReady (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent.deactivate (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent.getCommandDataForTargetIDAndMarkerType (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._removeReplyContributionFromPlayer (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._onVehicleStateUpdated (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent.isTargetAllyCommittedToMe (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._tryRemovalOfPreviousLocationCommands (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._setInFocusCB (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._handleServerLocationCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._onAvatarBecomeNonPlayer (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._getTargetIDForCommandName (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._handleMark3DPosition (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._onCommandReceived (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._isLastPrebattleMarkerOwner (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._handleObjectiveCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._onArenaVehicleKilled (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._handleBaseCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent.removeActualTargetIfDestroyed (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._addCommandToList (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._onAvatarBecomePlayer (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._addReplyToCommandList (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._checkTemporarySticky (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._handleRegularCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._addEpicBattleEventListeners (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._onBattleCommunicationsSettingsChanged (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._onVehicleMarkerRemoved (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._handleReply (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._removeEpicBattleEventsListeners (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._setFocusedOnMarker (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._handleVehicleCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._getActionMarker (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._getCorrectReplyCommandName (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._handleClearChatCommands (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._removeActualTargetIfDestroyed (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._handleCancelReply (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._tryRemovingCommandFromMarker (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._getUniqueCallbackID (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._removeEventListenersAndClear (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatComponent._removeCommandMarkerCB (Runtime class dictionary)
- arena_components.advanced_chat_component - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- arena_components.advanced_chat_component - **IMPORTS** -> messenger.MessengerEntry (Runtime module namespace reference)
- arena_components.advanced_chat_component.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.Enum - **DECLARES_METHOD** -> arena_components.advanced_chat_component.Enum._member_type_ (Runtime class dictionary)
- arena_components.advanced_chat_component.Enum - **DECLARES_METHOD** -> arena_components.advanced_chat_component.Enum._convert (Runtime class dictionary)
- arena_components.advanced_chat_component - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- arena_components.advanced_chat_component - **IMPORTS** -> logging (Runtime module namespace reference)
- arena_components.advanced_chat_component - **IMPORTS** -> typing (Runtime module namespace reference)
- arena_components.advanced_chat_component.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.start (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.exit (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.stop (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleSessionProvider.shared (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- arena_components.advanced_chat_component.ClientArenaComponent - **INHERITS** -> components_base.component.Component (Runtime class __bases__)
- arena_components.advanced_chat_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.ClientArenaComponent.getSyncDataObjectData (Runtime class dictionary)
- arena_components.advanced_chat_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.ClientArenaComponent.destroy (Runtime class dictionary)
- arena_components.advanced_chat_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.ClientArenaComponent.removeSyncDataCallback (Runtime class dictionary)
- arena_components.advanced_chat_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.ClientArenaComponent.update (Runtime class dictionary)
- arena_components.advanced_chat_component.ClientArenaComponent - **DECLARES_METHOD** -> arena_components.advanced_chat_component.ClientArenaComponent.addSyncDataCallback (Runtime class dictionary)
- arena_components.advanced_chat_component.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- arena_components.advanced_chat_component.defaultdict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- arena_components.advanced_chat_component.defaultdict - **DECLARES_METHOD** -> arena_components.advanced_chat_component.defaultdict.copy (Runtime class dictionary)
- arena_components.advanced_chat_component - **EXPOSES_RUNTIME_INSTANCE** -> battleground.location_point_manager.LocationPointManager (Instance found in module global namespace)
- arena_components.advanced_chat_component.MarkerInFocus - **INHERITS** -> arena_components.advanced_chat_component.MarkerInFocus (Runtime class __bases__)
- arena_components.advanced_chat_component.MarkerInFocus - **DECLARES_METHOD** -> arena_components.advanced_chat_component.MarkerInFocus.isFocused (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleCommunicationsSettings.showCalloutMessages (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleCommunicationsSettings.showCommendationsFeedbackOnReceive (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleCommunicationsSettings.showInPlayerList (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleCommunicationsSettings.isEnabled (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleCommunicationsSettings.showBaseMarkers (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleCommunicationsSettings.showStickyMarkers (Runtime property descriptor)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleCommunicationsSettings.fini (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings - **DECLARES_METHOD** -> arena_components.advanced_chat_component.IBattleCommunicationsSettings.init (Runtime class dictionary)
- arena_components.advanced_chat_component.IBattleCommunicationsSettings - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.IBattleCommunicationsSettings.showLocationMarkers (Runtime property descriptor)
- arena_components.advanced_chat_component - **IMPORTS** -> helpers.CallbackDelayer (Runtime module namespace reference)
- arena_components.advanced_chat_component - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- arena_components.advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> arena_components.advanced_chat_component._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> arena_components.advanced_chat_component._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> arena_components.advanced_chat_component._ACTIONS.getActionName (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> arena_components.advanced_chat_component._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> arena_components.advanced_chat_component._ACTIONS.isUnitChatAction (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> arena_components.advanced_chat_component._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> arena_components.advanced_chat_component._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- arena_components.advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> arena_components.advanced_chat_component._ACTIONS.isBattleChatAction (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatCommandData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- arena_components.advanced_chat_component.AdvancedChatCommandData - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatCommandData._make (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatCommandData - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatCommandData._replace (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatCommandData - **DECLARES_METHOD** -> arena_components.advanced_chat_component.AdvancedChatCommandData._asdict (Runtime class dictionary)
- arena_components.advanced_chat_component.AdvancedChatCommandData - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.AdvancedChatCommandData.commandCreatorVehID (Runtime property descriptor)
- arena_components.advanced_chat_component.AdvancedChatCommandData - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.AdvancedChatCommandData.owners (Runtime property descriptor)
- arena_components.advanced_chat_component.AdvancedChatCommandData - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.AdvancedChatCommandData.callbackID (Runtime property descriptor)
- arena_components.advanced_chat_component.AdvancedChatCommandData - **DECLARES_PROPERTY** -> arena_components.advanced_chat_component.AdvancedChatCommandData.command (Runtime property descriptor)
- arena_components.advanced_chat_component.MESSENGER_COMMAND_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_components.advanced_chat_component.BattleCommandFactory - **INHERITS** -> messenger.proto.interfaces.IBattleCommandFactory (Runtime class __bases__)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.createByGlobalMsgName (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.createByObjectiveIndex (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.createSPGAimTargetCommand (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.createByBaseIndexAndName (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.getEnemyTargetCommandsIDs (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.createClearChatCommandsFromTarget (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.create4Reload (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.createReplyByName (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.createByPosition (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.createCancelReplyByName (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.createByName (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.createByNameTarget (Runtime class dictionary)
- arena_components.advanced_chat_component.BattleCommandFactory - **DECLARES_METHOD** -> arena_components.advanced_chat_component.BattleCommandFactory.createByAction (Runtime class dictionary)
- arena_components.advanced_chat_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- arena_components.advanced_chat_component - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- arena_components.advanced_chat_component.ReplyState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- arena_components.advanced_chat_component.ReplyState - **DECLARES_METHOD** -> arena_components.advanced_chat_component.ReplyState._member_type_ (Runtime class dictionary)