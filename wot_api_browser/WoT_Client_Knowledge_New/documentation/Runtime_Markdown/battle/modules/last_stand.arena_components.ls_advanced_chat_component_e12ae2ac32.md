# last_stand.arena_components.ls_advanced_chat_component

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.arena_components.ls_advanced_chat_component
- **Objects:** 125
- **Updated:** 2026-12-02 11:20:24

## Objects

### last_stand.arena_components.ls_advanced_chat_component

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/arena_components/ls_advanced_chat_component.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "AdvancedChatComponent", 
    "BATTLE_CHAT_COMMAND_NAMES", 
    "BATTLE_CTRL_ID", 
    "BigWorld", 
    "ChatCommandChange", 
    "EMPTY_CHAT_CMD_FLAG", 
    "EMPTY_STATE", 
    "IBattleSessionProvider", 
    "LSAdvancedChatComponent", 
    "LSMarkerComponentNames", 
    "LS_BATTLE_CHAT_COMMANDS", 
    "LS_OBELISK_ACTIVE_TIME", 
    "MarkerType", 
    "_ACTIONS", 
    "_actionMarkerByComponents", 
    "absolute_import", 
    "avatar_getter", 
    "dependency", 
    "g_locationPointManager", 
    "partial", 
    "viewitems"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent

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

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addCommandToList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addEpicBattleEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addPositiveMarkerAboveCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMarkerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addReplyToCommandList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replierVehicleID, targetID, repliedToCommandID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._chatCommandsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmdMarkerType, cmdTargetID, cmdID, senderVehID, typeOfUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._checkTemporarySticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandID, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getActionMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmdID, cmdTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getCommandCreatorVehID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getCorrectReplyCommandName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replyActionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getTargetIDForCommandName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getUniqueCallbackID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleBaseCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandName, cmdCreatorID, cmdID, cmdTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleCancelReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleClearChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleMark3DPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandTargetID, creatorVehicleID, commandID, commandName, commandDuration, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleObjectiveCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandName, cmdCreatorID, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleRegularCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleServerLocationCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleTargetPointCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, senderID, commandID, cmdName, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleVehicleCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, senderID, commandID, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._isAliveVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._isLastPrebattleMarkerOwner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cmdMarkerType, cmdID, commandData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._isPrebattleWaypoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cmdMarkerType, cmdID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._me_onBattleUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._notifyReplyCommandUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierVehicleID, commandID, oldReplyCount, newReplycount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onAvatarBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onBattleCommunicationsSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onDestructibleEntityStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onSectorBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseId, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onServerCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onVehicleMarkerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Battle Interface and HUD, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeActiveCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeActualTargetIfDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands, playerVehID, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeCommandMarkerCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, removeCommandID, removeCommandTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeEpicBattleEventsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeEventListenersAndClear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeReplyContributionFromPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replierVehID, newTargetType, newTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._setFocusedOnMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType, repliedToCommandID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._setInFocusCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandID, commandTargetID, markerType, isOneShot, isTemporary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._tryRemovalOfPreviousLocationCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ucmdCreatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._tryRemovingCommandFromMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.getCommandDataForTargetIDAndMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.getReplyStateForTargetIDAndMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.isTargetAllyCommittedToMe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.removeActualTargetIfDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.BATTLE_CHAT_COMMAND_NAMES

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

### last_stand.arena_components.ls_advanced_chat_component.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "LS_BATTLE_GUI_CTRL", 
    "LS_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.ChatCommandChange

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

### last_stand.arena_components.ls_advanced_chat_component.ChatCommandChange._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.ChatCommandChange"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.EMPTY_CHAT_CMD_FLAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.EMPTY_STATE

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider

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

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Controls and Input

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Security and Validation

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Replays and Battle Recording

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider"
}

**Additional Topics:** Ballistics and Shells, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_chatCommandsUpdated", 
    "_cleanObeliskCommandVehicle", 
    "_cleanObeliskCommands", 
    "_getActionMarker", 
    "_handleRegularCommand", 
    "_removeEventListenersAndClear", 
    "cleanup", 
    "guiSessionProvider", 
    "lsBattleGuiCtrl"
  ], 
  "bases": [
    "arena_components.advanced_chat_component.AdvancedChatComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._chatCommandsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmdMarkerType, cmdTargetID, cmdID, senderVehID, typeOfUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._cleanObeliskCommandVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, senderID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._cleanObeliskCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._getActionMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmdID, cmdTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._handleRegularCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._removeEventListenersAndClear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent.cleanup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent.lsBattleGuiCtrl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.LSMarkerComponentNames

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.arena_components.ls_advanced_chat_component.LS_BATTLE_CHAT_COMMANDS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LS_OBELISK", 
    "LS_OBELISK_HELP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.LS_OBELISK_ACTIVE_TIME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.MarkerType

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

### last_stand.arena_components.ls_advanced_chat_component.MarkerType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.MarkerType"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.arena_components.ls_advanced_chat_component.MarkerType.getEnumValueByName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (markerTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component.MarkerType"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS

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

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.adminChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.battleChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.getActionName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isBattleChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isChatActionSusceptibleToBan

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isRateLimitedBroadcastFromClient

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isUnitChatAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component._ACTIONS.unitChatCommandFromActionID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (actionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.arena_components.ls_advanced_chat_component._ACTIONS"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.arena_components.ls_advanced_chat_component.g_locationPointManager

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

### last_stand.arena_components.ls_advanced_chat_component.partial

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

### last_stand.arena_components.ls_advanced_chat_component.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

## Relationships

- last_stand.arena_components.ls_advanced_chat_component.ChatCommandChange - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.ChatCommandChange - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.ChatCommandChange._member_type_ (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component - **EXPOSES_RUNTIME_INSTANCE** -> battleground.location_point_manager.LocationPointManager (Instance found in module global namespace)
- last_stand.arena_components.ls_advanced_chat_component.LS_BATTLE_CHAT_COMMANDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component._ACTIONS.unitChatCommandFromActionID (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component._ACTIONS.adminChatCommandFromActionID (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component._ACTIONS.getActionName (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component._ACTIONS.battleChatCommandFromActionID (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isUnitChatAction (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isChatActionSusceptibleToBan (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isRateLimitedBroadcastFromClient (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component._ACTIONS - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component._ACTIONS.isBattleChatAction (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent - **INHERITS** -> arena_components.advanced_chat_component.AdvancedChatComponent (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._handleRegularCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._chatCommandsUpdated (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._cleanObeliskCommands (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._getActionMarker (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent.cleanup (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent - **DECLARES_PROPERTY** -> last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent.lsBattleGuiCtrl (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._removeEventListenersAndClear (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.LSAdvancedChatComponent._cleanObeliskCommandVehicle (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.LSMarkerComponentNames - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.getReplyStateForTargetIDAndMarkerType (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._notifyReplyCommandUpdate (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.activate (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._chatCommandsUpdated (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleTargetPointCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._isPrebattleWaypoint (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addPositiveMarkerAboveCreator (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onDestructibleEntityStateChanged (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._isAliveVehicle (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeActiveCommands (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._me_onBattleUserActionReceived (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onSectorBaseCaptured (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onServerCommandReceived (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addEventListeners (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getCommandCreatorVehID (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onAvatarReady (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.deactivate (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.getCommandDataForTargetIDAndMarkerType (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeReplyContributionFromPlayer (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onVehicleStateUpdated (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.isTargetAllyCommittedToMe (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._tryRemovalOfPreviousLocationCommands (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._setInFocusCB (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleServerLocationCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onAvatarBecomeNonPlayer (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getTargetIDForCommandName (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleMark3DPosition (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onCommandReceived (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._isLastPrebattleMarkerOwner (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleObjectiveCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onArenaVehicleKilled (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleBaseCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent.removeActualTargetIfDestroyed (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addCommandToList (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onAvatarBecomePlayer (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addReplyToCommandList (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._checkTemporarySticky (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleRegularCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._addEpicBattleEventListeners (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onBattleCommunicationsSettingsChanged (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._onVehicleMarkerRemoved (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleReply (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeEpicBattleEventsListeners (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._setFocusedOnMarker (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleVehicleCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getActionMarker (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getCorrectReplyCommandName (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleClearChatCommands (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeActualTargetIfDestroyed (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._handleCancelReply (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._tryRemovingCommandFromMarker (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._getUniqueCallbackID (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeEventListenersAndClear (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.AdvancedChatComponent._removeCommandMarkerCB (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.dynamic (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.battleCache (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.start (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.exit (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.stop (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.shared (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_PROPERTY** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.invitations (Runtime property descriptor)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.getCtx (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.MarkerType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component.MarkerType - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.MarkerType._member_type_ (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.MarkerType - **DECLARES_METHOD** -> last_stand.arena_components.ls_advanced_chat_component.MarkerType.getEnumValueByName (Runtime class dictionary)
- last_stand.arena_components.ls_advanced_chat_component.BATTLE_CHAT_COMMAND_NAMES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.arena_components.ls_advanced_chat_component - **IMPORTS** -> BigWorld (Runtime module namespace reference)