# arena_components.player_type_specific_components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/arena_components.player_type_specific_components
- **Objects:** 178
- **Updated:** 2026-12-02 10:57:26

## Objects

### arena_components.player_type_specific_components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/arena_components/player_type_specific_components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AdvancedChatComponent", 
    "ArenaEquipmentComponent", 
    "EpicBattlePlayerDataComponent", 
    "EpicSectorWarningComponent", 
    "OvertimeComponent", 
    "PlayerDataComponent", 
    "absolute_import", 
    "collectAdvancedChatComponent", 
    "getDefaultComponents", 
    "getPlayerTypeSpecificComponentsForEpicBattle", 
    "getPlayerTypeSpecificComponentsForEpicRandom"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent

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

### arena_components.player_type_specific_components.AdvancedChatComponent._addCommandToList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._addEpicBattleEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._addEventListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._addPositiveMarkerAboveCreator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleMarkerID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.player_type_specific_components.AdvancedChatComponent._addReplyToCommandList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replierVehicleID, targetID, repliedToCommandID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._chatCommandsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmdMarkerType, cmdTargetID, cmdID, senderVehID, typeOfUpdate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._checkTemporarySticky

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandID, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._getActionMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmdID, cmdTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.player_type_specific_components.AdvancedChatComponent._getCommandCreatorVehID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._getCorrectReplyCommandName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replyActionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._getTargetIDForCommandName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._getUniqueCallbackID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### arena_components.player_type_specific_components.AdvancedChatComponent._handleBaseCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandName, cmdCreatorID, cmdID, cmdTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._handleCancelReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._handleClearChatCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._handleMark3DPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandTargetID, creatorVehicleID, commandID, commandName, commandDuration, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._handleObjectiveCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandName, cmdCreatorID, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### arena_components.player_type_specific_components.AdvancedChatComponent._handleRegularCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._handleReply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._handleServerLocationCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._handleTargetPointCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, senderID, commandID, cmdName, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._handleVehicleCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, senderID, commandID, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._isAliveVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._isLastPrebattleMarkerOwner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cmdMarkerType, cmdID, commandData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.player_type_specific_components.AdvancedChatComponent._isPrebattleWaypoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cmdMarkerType, cmdID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._me_onBattleUserActionReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionID, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._notifyReplyCommandUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, replierVehicleID, commandID, oldReplyCount, newReplycount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._onArenaVehicleKilled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, attackerID, equipmentID, reason, numVehiclesAffected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._onAvatarBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._onBattleCommunicationsSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._onCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._onDestructibleEntityStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._onSectorBaseCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, baseId, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._onServerCommandReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._onVehicleMarkerRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Battle Interface and HUD, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._removeActiveCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._removeActualTargetIfDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commands, playerVehID, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._removeCommandMarkerCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, removeCommandID, removeCommandTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.player_type_specific_components.AdvancedChatComponent._removeEpicBattleEventsListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._removeEventListenersAndClear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Events and Handlers, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.AdvancedChatComponent._removeReplyContributionFromPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, replierVehID, newTargetType, newTargetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._setFocusedOnMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType, repliedToCommandID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.player_type_specific_components.AdvancedChatComponent._setInFocusCB

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, commandID, commandTargetID, markerType, isOneShot, isTemporary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._tryRemovalOfPreviousLocationCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ucmdCreatorID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent._tryRemovingCommandFromMarker

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.player_type_specific_components.AdvancedChatComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent.getCommandDataForTargetIDAndMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.player_type_specific_components.AdvancedChatComponent.getReplyStateForTargetIDAndMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### arena_components.player_type_specific_components.AdvancedChatComponent.isTargetAllyCommittedToMe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.AdvancedChatComponent.removeActualTargetIfDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, markerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.AdvancedChatComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_ArenaEquipmentComponent__checkAffectComponent", 
    "_ArenaEquipmentComponent__doUpdateSmokePostEffect", 
    "_ArenaEquipmentComponent__dynamicObjectsCache", 
    "_ArenaEquipmentComponent__evaluateEffectSourceData", 
    "_ArenaEquipmentComponent__evaluateExposedData", 
    "_ArenaEquipmentComponent__getMotor", 
    "_ArenaEquipmentComponent__onCameraChanged", 
    "_ArenaEquipmentComponent__onSmokeScreenUpdated", 
    "_ArenaEquipmentComponent__onVehicleStateUpdated", 
    "_ArenaEquipmentComponent__removeEffect", 
    "_ArenaEquipmentComponent__restartEffectData", 
    "_ArenaEquipmentComponent__subscribe", 
    "_ArenaEquipmentComponent__unsubscribe", 
    "_ArenaEquipmentComponent__updateExposedToEffect", 
    "_ArenaEquipmentComponent__updateSmokePostEffect", 
    "_updateEffectSource", 
    "activate", 
    "deactivate", 
    "removeHealPoint", 
    "removeInspire", 
    "removeRepairPoint", 
    "sessionProvider", 
    "updateDebuff", 
    "updateHealOverTime", 
    "updateHealing", 
    "updateHealingSource", 
    "updateInspired", 
    "updateInspiringSource"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__checkAffectComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, affectComponentType, isInfluenceZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__doUpdateSmokePostEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateEffectSourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, period, effect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateExposedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data, period, effect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__getMotor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__onCameraChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Camera and View, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__onSmokeScreenUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, User Interface, Visual Effects, Entities and Components

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__onVehicleStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface, Vehicles

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__removeEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleId, effect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__restartEffectData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, Events and Handlers, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__updateExposedToEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, senderKey, startTime, endTime, inactivationStartTime, inactivationEndTime, primary, equipmentID, effect, isInfluenceZone, inactivationSource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__updateSmokePostEffect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent._updateEffectSource

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Visual Effects, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent.removeHealPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent.removeInspire

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent.removeRepairPoint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent.updateDebuff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, equipmentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent.updateHealOverTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, senderKey, startTime, endTime, inactivationStartTime, inactivationEndTime, isInfluenceZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent.updateHealing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, senderKey, startTime, endTime, inactivationStartTime, inactivationEndTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent.updateHealingSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, startTime, endTime, inactivationDelay, healingSourceRadius)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent.updateInspired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, startTime, endTime, inactivationStartTime, inactivationEndTime, primary, equipmentID, inactivationSource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.ArenaEquipmentComponent.updateInspiringSource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, startTime, endTime, inactivationDelay, inspireSourceRadius, equipmentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.ArenaEquipmentComponent"
}

**Additional Topics:** Equipment and Consumables, Entities and Components, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 43, 
  "attribute_names": [
    "_EpicBattlePlayerDataComponent__getHQSectorID", 
    "_EpicBattlePlayerDataComponent__getPlayerLives", 
    "_EpicBattlePlayerDataComponent__getPlayerSectorID", 
    "_EpicBattlePlayerDataComponent__getRespawnLane", 
    "_EpicBattlePlayerDataComponent__onFrontlineCenterOfMassUpdated", 
    "_EpicBattlePlayerDataComponent__onLiveUpdateTimerUpdated", 
    "_EpicBattlePlayerDataComponent__onLivesPerTeamGroupUpdated", 
    "_EpicBattlePlayerDataComponent__onPlayerOutOfLivesAdded", 
    "_EpicBattlePlayerDataComponent__onPlayerOutOfLivesDeleted", 
    "_EpicBattlePlayerDataComponent__onRespawnOffsetsUpdated", 
    "_EpicBattlePlayerDataComponent__updatePlayerOutOfLives", 
    "_EpicBattlePlayerDataComponent__vehiclePlayerSectorUpdated", 
    "_vehiclePlayerGroupsUpdated", 
    "activate", 
    "deactivate", 
    "getFrontlineCenters", 
    "getGameTimeToAddPerCapture", 
    "getGameTimeToAddWhenAllCaptured", 
    "getPhysicalLaneForVehicle", 
    "getPhysicalSectorForAllVehicles", 
    "getPhysicalSectorForVehicle", 
    "getPlayerGroupForPlayer", 
    "getPlayerGroupForVehicle", 
    "getPlayerInHQSector", 
    "getPlayerLivesForTeam", 
    "getPlayerLivesForTeamAndGroup", 
    "getPlayersForTeamAndGroup", 
    "getRespawnOffsetsForTeam", 
    "hqSectorID", 
    "physicalLane", 
    "physicalSectorGroup", 
    "playerLives", 
    "playerSectorID", 
    "playerXP", 
    "reinforcementTimer", 
    "respawnLane", 
    "setPhysicalLane", 
    "setPlayerLaneByPlayerGroups", 
    "setPlayerXP", 
    "setPurchasedAbilities"
  ], 
  "bases": [
    "arena_components.player_data_component.PlayerDataComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getHQSectorID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerSectorID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getRespawnLane

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onFrontlineCenterOfMassUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLiveUpdateTimerUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLivesPerTeamGroupUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesDeleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onRespawnOffsetsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__updatePlayerOutOfLives

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, playerList, hasRespawns)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__vehiclePlayerSectorUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._vehiclePlayerGroupsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getFrontlineCenters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getGameTimeToAddPerCapture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, idInPlayerGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getGameTimeToAddWhenAllCaptured

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPhysicalLaneForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPhysicalSectorForAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPhysicalSectorForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerGroupForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerGroupForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerInHQSector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerLivesForTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerLivesForTeamAndGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamId, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayersForTeamAndGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teamId, groupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getRespawnOffsetsForTeam

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, team)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.hqSectorID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.physicalLane

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.physicalSectorGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.playerLives

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.playerSectorID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.playerXP

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.reinforcementTimer

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Timers and Scheduling

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.respawnLane

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPhysicalLane

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPlayerLaneByPlayerGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPlayerXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPurchasedAbilities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, purchasedAbilities)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicBattlePlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Store and Purchases

### arena_components.player_type_specific_components.EpicSectorWarningComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_EpicSectorWarningComponent__calcEdgeLine", 
    "_EpicSectorWarningComponent__getNodeGeometry", 
    "_EpicSectorWarningComponent__onAvatarReady", 
    "_EpicSectorWarningComponent__onPlayerInProtectionZone", 
    "_EpicSectorWarningComponent__onPlayerSectorGroupChanged", 
    "_EpicSectorWarningComponent__onProtectionZoneActive", 
    "_EpicSectorWarningComponent__onProtectionZoneAdded", 
    "_EpicSectorWarningComponent__onSectorAdded", 
    "_EpicSectorWarningComponent__onSectorGroupTransitionTimeChanged", 
    "_EpicSectorWarningComponent__onSectorGroupUpdated", 
    "_EpicSectorWarningComponent__showEdgeState", 
    "_EpicSectorWarningComponent__showWarning", 
    "_EpicSectorWarningComponent__startCountdownTimer", 
    "_EpicSectorWarningComponent__tick", 
    "_EpicSectorWarningComponent__updateProtectionZone", 
    "activate", 
    "deactivate", 
    "destroy", 
    "edges", 
    "getEdgeByID", 
    "getEdgeIdsByNodeId", 
    "protectionZones", 
    "warnings"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__calcEdgeLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeIdA, nodeIdB)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__getNodeGeometry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerInProtectionZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneId, isInZone)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerSectorGroupChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newNodeID, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneId, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneId, position, bound)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sector, sectorGroup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupTransitionTimeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorGroupId, oldTime, newTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId, state, center, bounds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__showEdgeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__showWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromNodeId, toNodeId, warningType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__startCountdownTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectorGroupId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__tick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__updateProtectionZone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, zoneId, isInZone, isZoneActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicSectorWarningComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicSectorWarningComponent.edges

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent.getEdgeByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, edgeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent.getEdgeIdsByNodeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.EpicSectorWarningComponent.protectionZones

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Armor and Protection, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.EpicSectorWarningComponent.warnings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.EpicSectorWarningComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Logging and Diagnostics

### arena_components.player_type_specific_components.OvertimeComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_OvertimeComponent__endOvertime", 
    "_OvertimeComponent__onDataChanged", 
    "_OvertimeComponent__onDurationUpdated", 
    "_OvertimeComponent__onEndTimeUpdated", 
    "_OvertimeComponent__startOvertime", 
    "activate", 
    "deactivate", 
    "destroy", 
    "duration", 
    "endTime", 
    "isActive"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__endOvertime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__onDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__onDurationUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, duration)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__onEndTimeUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, endTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__startOvertime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.OvertimeComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.OvertimeComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.OvertimeComponent.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.OvertimeComponent.duration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.OvertimeComponent.endTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.OvertimeComponent.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.OvertimeComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.PlayerDataComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PlayerDataComponent__getPlayerGroups", 
    "_PlayerDataComponent__getPlayerRank", 
    "_PlayerDataComponent__onTeamRanksUpdated", 
    "_vehiclePlayerGroupsUpdated", 
    "activate", 
    "deactivate", 
    "getPlayerGroupForPlayer", 
    "getPlayerGroupForVehicle", 
    "getTresholdForRanks", 
    "playerGroups", 
    "playerGroupsEnabled", 
    "playerIngameRanksEnabled", 
    "playerRank"
  ], 
  "bases": [
    "arena_component_system.client_arena_component_system.ClientArenaComponent"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.PlayerDataComponent._PlayerDataComponent__getPlayerGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.PlayerDataComponent._PlayerDataComponent__getPlayerRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.PlayerDataComponent._PlayerDataComponent__onTeamRanksUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.PlayerDataComponent._vehiclePlayerGroupsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.player_type_specific_components.PlayerDataComponent.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.PlayerDataComponent.deactivate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.PlayerDataComponent.getPlayerGroupForPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.PlayerDataComponent.getPlayerGroupForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Vehicles

### arena_components.player_type_specific_components.PlayerDataComponent.getTresholdForRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.PlayerDataComponent.playerGroups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.PlayerDataComponent.playerGroupsEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.PlayerDataComponent.playerIngameRanksEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.PlayerDataComponent.playerRank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "arena_components.player_type_specific_components.PlayerDataComponent"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.collectAdvancedChatComponent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### arena_components.player_type_specific_components.getDefaultComponents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.getPlayerTypeSpecificComponentsForEpicBattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### arena_components.player_type_specific_components.getPlayerTypeSpecificComponentsForEpicRandom

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

## Relationships

- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **INHERITS** -> arena_components.player_data_component.PlayerDataComponent (Runtime class __bases__)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.activate (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPhysicalLane (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPlayerLaneByPlayerGroups (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.playerXP (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLiveUpdateTimerUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPurchasedAbilities (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onRespawnOffsetsUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onFrontlineCenterOfMassUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onLivesPerTeamGroupUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesAdded (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getRespawnOffsetsForTeam (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__vehiclePlayerSectorUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerGroupForPlayer (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerGroupForVehicle (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.playerSectorID (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.hqSectorID (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPhysicalSectorForAllVehicles (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayersForTeamAndGroup (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerSectorID (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__onPlayerOutOfLivesDeleted (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getGameTimeToAddWhenAllCaptured (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.playerLives (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPhysicalSectorForVehicle (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerInHQSector (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getFrontlineCenters (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.physicalSectorGroup (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getGameTimeToAddPerCapture (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getRespawnLane (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPhysicalLaneForVehicle (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__updatePlayerOutOfLives (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerLivesForTeam (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.reinforcementTimer (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.respawnLane (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getHQSectorID (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.getPlayerLivesForTeamAndGroup (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.physicalLane (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.setPlayerXP (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent.deactivate (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._vehiclePlayerGroupsUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicBattlePlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicBattlePlayerDataComponent._EpicBattlePlayerDataComponent__getPlayerLives (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.player_type_specific_components.OvertimeComponent - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- arena_components.player_type_specific_components.OvertimeComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.OvertimeComponent.activate (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.OvertimeComponent.deactivate (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.OvertimeComponent.endTime (Runtime property descriptor)
- arena_components.player_type_specific_components.OvertimeComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.OvertimeComponent.isActive (Runtime property descriptor)
- arena_components.player_type_specific_components.OvertimeComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__endOvertime (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.OvertimeComponent.duration (Runtime property descriptor)
- arena_components.player_type_specific_components.OvertimeComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.OvertimeComponent.destroy (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__onDurationUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__onEndTimeUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__startOvertime (Runtime class dictionary)
- arena_components.player_type_specific_components.OvertimeComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.OvertimeComponent._OvertimeComponent__onDataChanged (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent.activate (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__onSmokeScreenUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent.removeInspire (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__checkAffectComponent (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent.updateHealOverTime (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateExposedData (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__onVehicleStateUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__updateSmokePostEffect (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__removeEffect (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent.updateHealing (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent.updateInspiringSource (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._updateEffectSource (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent.updateDebuff (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent.updateInspired (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__subscribe (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent.removeHealPoint (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__onCameraChanged (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent.deactivate (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__unsubscribe (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__doUpdateSmokePostEffect (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent.removeRepairPoint (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__updateExposedToEffect (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__evaluateEffectSourceData (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent.updateHealingSource (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__restartEffectData (Runtime class dictionary)
- arena_components.player_type_specific_components.ArenaEquipmentComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.ArenaEquipmentComponent._ArenaEquipmentComponent__getMotor (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.PlayerDataComponent.playerGroups (Runtime property descriptor)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.PlayerDataComponent.getTresholdForRanks (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.PlayerDataComponent.getPlayerGroupForPlayer (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.PlayerDataComponent.playerRank (Runtime property descriptor)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.PlayerDataComponent.deactivate (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.PlayerDataComponent.getPlayerGroupForVehicle (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.PlayerDataComponent.playerGroupsEnabled (Runtime property descriptor)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.PlayerDataComponent.activate (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.PlayerDataComponent._PlayerDataComponent__onTeamRanksUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.PlayerDataComponent._PlayerDataComponent__getPlayerGroups (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.PlayerDataComponent._vehiclePlayerGroupsUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.PlayerDataComponent.playerIngameRanksEnabled (Runtime class dictionary)
- arena_components.player_type_specific_components.PlayerDataComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.PlayerDataComponent._PlayerDataComponent__getPlayerRank (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent.getReplyStateForTargetIDAndMarkerType (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._notifyReplyCommandUpdate (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent.activate (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._chatCommandsUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._handleTargetPointCommand (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._isPrebattleWaypoint (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._addPositiveMarkerAboveCreator (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._onDestructibleEntityStateChanged (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._isAliveVehicle (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._removeActiveCommands (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._me_onBattleUserActionReceived (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._onSectorBaseCaptured (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._onServerCommandReceived (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._addEventListeners (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._getCommandCreatorVehID (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._onAvatarReady (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent.deactivate (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent.getCommandDataForTargetIDAndMarkerType (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._removeReplyContributionFromPlayer (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._onVehicleStateUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent.isTargetAllyCommittedToMe (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._tryRemovalOfPreviousLocationCommands (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._setInFocusCB (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._handleServerLocationCommand (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._onAvatarBecomeNonPlayer (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._getTargetIDForCommandName (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._handleMark3DPosition (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._onCommandReceived (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._isLastPrebattleMarkerOwner (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._handleObjectiveCommand (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._onArenaVehicleKilled (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._handleBaseCommand (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent.removeActualTargetIfDestroyed (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._addCommandToList (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._onAvatarBecomePlayer (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._addReplyToCommandList (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._checkTemporarySticky (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._handleRegularCommand (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._addEpicBattleEventListeners (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._onBattleCommunicationsSettingsChanged (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._onVehicleMarkerRemoved (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._handleReply (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._removeEpicBattleEventsListeners (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._setFocusedOnMarker (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._handleVehicleCommand (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._getActionMarker (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._getCorrectReplyCommandName (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._handleClearChatCommands (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._removeActualTargetIfDestroyed (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._handleCancelReply (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._tryRemovingCommandFromMarker (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._getUniqueCallbackID (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._removeEventListenersAndClear (Runtime class dictionary)
- arena_components.player_type_specific_components.AdvancedChatComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.AdvancedChatComponent._removeCommandMarkerCB (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **INHERITS** -> arena_component_system.client_arena_component_system.ClientArenaComponent (Runtime class __bases__)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent.activate (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent.getEdgeByID (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.EpicSectorWarningComponent.warnings (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerInProtectionZone (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__showEdgeState (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__showWarning (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__startCountdownTimer (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__updateProtectionZone (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onPlayerSectorGroupChanged (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneAdded (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__tick (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent.getEdgeIdsByNodeId (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupTransitionTimeChanged (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onProtectionZoneActive (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__calcEdgeLine (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent.deactivate (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorGroupUpdated (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.EpicSectorWarningComponent.protectionZones (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_PROPERTY** -> arena_components.player_type_specific_components.EpicSectorWarningComponent.edges (Runtime property descriptor)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onAvatarReady (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent.destroy (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__onSectorAdded (Runtime class dictionary)
- arena_components.player_type_specific_components.EpicSectorWarningComponent - **DECLARES_METHOD** -> arena_components.player_type_specific_components.EpicSectorWarningComponent._EpicSectorWarningComponent__getNodeGeometry (Runtime class dictionary)