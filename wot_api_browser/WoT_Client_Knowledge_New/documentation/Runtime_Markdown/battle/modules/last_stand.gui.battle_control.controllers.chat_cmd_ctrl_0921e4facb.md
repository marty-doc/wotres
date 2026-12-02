# last_stand.gui.battle_control.controllers.chat_cmd_ctrl

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/last_stand.gui.battle_control.controllers.chat_cmd_ctrl
- **Objects:** 55
- **Updated:** 2026-12-02 11:20:27

## Objects

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/battle_control/controllers/chat_cmd_ctrl.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BigWorld", 
    "ChatCommandsController", 
    "CommandMapping", 
    "ILSController", 
    "LSChatCommandsController", 
    "LS_BATTLE_CHAT_COMMANDS", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getAimedAtVehicleOrObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getReloadTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isProhibitedToSendIfDeadOrObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPG

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPGAndInStrategicOrArtyMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isTargetCorrect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, target)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onBattleCommunicationChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onMarkersManagerMarkersCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__sendChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getAimedAtTargetData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getControllerID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getReplyStateForTargetIDAndMarkerType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Battle Interface and HUD

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleChatCommand

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.isTargetAllyCommittedToMe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAdvancedPositionPing

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToObjective

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Missions and Objectives

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToPosition3D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCancelReplyChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendClearChatCommandsFromTarget

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, targetMarkerType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmdName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommandToBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendEpicGlobalCommand

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReloadingCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReplyChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendTargetedCommand

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.startControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.stopControl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "getConfig", 
    "getModeSettings", 
    "getSuitableVehicles", 
    "getVehiclesConfig", 
    "getVehiclesCriteria", 
    "isAvailable", 
    "isBattlesEnabled", 
    "isEnabled", 
    "isEventPrb", 
    "isHangar3dPointRewardVisible", 
    "isHangar3dPointVisible", 
    "isInfoPageEnabled", 
    "isIntroVideoEnabled", 
    "isLootBoxEntryPointEnabled", 
    "isMetaInfoEnabled", 
    "isParallaxEnabled", 
    "isPromoScreenEnabled", 
    "lootBoxesEvent", 
    "onEventDisabled", 
    "onSettingsUpdate", 
    "openHangar", 
    "selectBattle", 
    "selectRandomMode"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getVehiclesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getVehiclesCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isBattlesEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isEventPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isHangar3dPointRewardVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isHangar3dPointVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isInfoPageEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isIntroVideoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isLootBoxEntryPointEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isMetaInfoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isParallaxEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isPromoScreenEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.lootBoxesEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.openHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.selectBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.selectRandomMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, User Interface

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LSChatCommandsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_lsCtrl", 
    "handleContexChatCommand"
  ], 
  "bases": [
    "gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LSChatCommandsController.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LSChatCommandsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Social Features and Communication

### last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LS_BATTLE_CHAT_COMMANDS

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

## Relationships

- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LS_BATTLE_CHAT_COMMANDS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **INHERITS** -> gui.battle_control.controllers.interfaces.IBattleController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getReplyStateForTargetIDAndMarkerType (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendClearChatCommandsFromTarget (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReloadingCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendEpicGlobalCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.stopControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPG (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToPosition3D (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getReloadTime (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.handleContexChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAttentionToObjective (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__sendChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCancelReplyChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isSPGAndInStrategicOrArtyMode (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendReplyChatCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getControllerID (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.getAimedAtTargetData (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onBattleCommunicationChanged (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendCommandToBase (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.isTargetAllyCommittedToMe (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendAdvancedPositionPing (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__getAimedAtVehicleOrObject (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isProhibitedToSendIfDeadOrObserver (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.sendTargetedCommand (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController.startControl (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__isTargetCorrect (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController._ChatCommandsController__onMarkersManagerMarkersCreated (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isInfoPageEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_PROPERTY** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.lootBoxesEvent (Runtime property descriptor)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.selectBattle (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isIntroVideoEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isLootBoxEntryPointEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isBattlesEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.openHangar (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isPromoScreenEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isHangar3dPointVisible (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getVehiclesCriteria (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getVehiclesConfig (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isParallaxEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isEventPrb (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getSuitableVehicles (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isMetaInfoEnabled (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getConfig (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.selectRandomMode (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.getModeSettings (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isAvailable (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.ILSController.isHangar3dPointRewardVisible (Runtime class dictionary)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> CommandMapping (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LSChatCommandsController - **INHERITS** -> gui.battle_control.controllers.chat_cmd_ctrl.ChatCommandsController (Runtime class __bases__)
- last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LSChatCommandsController - **DECLARES_METHOD** -> last_stand.gui.battle_control.controllers.chat_cmd_ctrl.LSChatCommandsController.handleContexChatCommand (Runtime class dictionary)