# messenger.formatters.chat_message

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/messenger.formatters.chat_message
- **Objects:** 183
- **Updated:** 2026-12-02 11:21:45

## Objects

### messenger.formatters.chat_message

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/messenger/formatters/chat_message.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CommonMessageBuilder", 
    "IBattleSessionProvider", 
    "ILobbyContext", 
    "LobbyMessageBuilder", 
    "MessengerStorageDescriptor", 
    "SquadMessageBuilder", 
    "TeamMessageBuilder", 
    "TimeFormatter", 
    "USER_GUI_TYPE", 
    "UsersStorage", 
    "_BattleMessageBuilder", 
    "absolute_import", 
    "dependency", 
    "escapeSmileys", 
    "g_settings", 
    "isCurrentPlayer", 
    "unicode"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.CommonMessageBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setColors"
  ], 
  "bases": [
    "messenger.formatters.chat_message._BattleMessageBuilder"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.CommonMessageBuilder.setColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.CommonMessageBuilder"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.IBattleSessionProvider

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

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.formatters.chat_message.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Damage and Destruction

### messenger.formatters.chat_message.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Social Features and Communication, Battle Logic, Entities and Components

### messenger.formatters.chat_message.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.formatters.chat_message.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.formatters.chat_message.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Controls and Input

### messenger.formatters.chat_message.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Security and Validation, Vehicles

### messenger.formatters.chat_message.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Replays and Battle Recording

### messenger.formatters.chat_message.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Social Features and Communication, Battle Logic, Entities and Components

### messenger.formatters.chat_message.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Social Features and Communication, Battle Logic, Entities and Components

### messenger.formatters.chat_message.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic, Social Features and Communication

### messenger.formatters.chat_message.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** User Interface, Social Features and Communication, Battle Logic, Entities and Components

### messenger.formatters.chat_message.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Missions and Objectives

### messenger.formatters.chat_message.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Vehicles

### messenger.formatters.chat_message.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Damage and Destruction, Vehicles

### messenger.formatters.chat_message.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Vehicles

### messenger.formatters.chat_message.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Vehicles

### messenger.formatters.chat_message.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Vehicles

### messenger.formatters.chat_message.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Entities and Components

### messenger.formatters.chat_message.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Vehicles

### messenger.formatters.chat_message.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Visual Effects, Vehicles

### messenger.formatters.chat_message.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.IBattleSessionProvider"
}

**Additional Topics:** Social Features and Communication, Ballistics and Shells, Battle Logic, Vehicles

### messenger.formatters.chat_message.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Clans and Team Play, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Client-Server Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Localization and Text, Resources and Configuration

### messenger.formatters.chat_message.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, Localization and Text, Resources and Configuration

### messenger.formatters.chat_message.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Localization and Text

### messenger.formatters.chat_message.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.ILobbyContext"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.LobbyMessageBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "build", 
    "getGroup", 
    "getGuiType", 
    "lobbyContext", 
    "setGroup", 
    "setGuiType", 
    "setName", 
    "setText", 
    "setTime", 
    "usersStorage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.LobbyMessageBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.LobbyMessageBuilder.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.LobbyMessageBuilder.getGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.LobbyMessageBuilder.setGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, group)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.LobbyMessageBuilder.setGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.LobbyMessageBuilder.setName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.LobbyMessageBuilder.setText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.LobbyMessageBuilder.setTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, time_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.LobbyMessageBuilder"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.MessengerStorageDescriptor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "get"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Social Features and Communication, Python API and Object Model, XML and Game Configuration

### messenger.formatters.chat_message.MessengerStorageDescriptor.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.MessengerStorageDescriptor"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model, XML and Game Configuration

### messenger.formatters.chat_message.SquadMessageBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setColors"
  ], 
  "bases": [
    "messenger.formatters.chat_message._BattleMessageBuilder"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.SquadMessageBuilder.setColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.SquadMessageBuilder"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TeamMessageBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setColors"
  ], 
  "bases": [
    "messenger.formatters.chat_message._BattleMessageBuilder"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TeamMessageBuilder.setColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TeamMessageBuilder"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_messageDateTimeFormat", 
    "getActualMsgTimeStr", 
    "getLongDatetimeFormat", 
    "getLongTimeFormat", 
    "getMessageEmptyFormatU", 
    "getMessageLongDatetimeFormat", 
    "getMessageLongTimeFormat", 
    "getMessageShortDateFormat", 
    "getMessageTimeFormat", 
    "getShortDateFormat", 
    "getShortDatetimeFormat", 
    "getShortTimeDateFormat", 
    "getShortTimeFormat"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.TimeFormatter"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.USER_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BREAKER", 
    "CURRENT_PLAYER", 
    "FRIEND", 
    "IGNORED", 
    "OTHER", 
    "RANGE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "_UsersStorage__breakers", 
    "_UsersStorage__clanMembersIDs", 
    "_UsersStorage__contacts", 
    "_UsersStorage__emptyGroups", 
    "_UsersStorage__openedGroups", 
    "_getCachedData", 
    "_getServerRevKey", 
    "_setCachedData", 
    "_syncEmptyGroups", 
    "addEmptyGroup", 
    "addUser", 
    "all", 
    "changeEmptyGroup", 
    "clear", 
    "clearBreakers", 
    "getClanMembersIterator", 
    "getCount", 
    "getEmptyGroups", 
    "getGroups", 
    "getGroupsDict", 
    "getList", 
    "getOpenedGroups", 
    "getUser", 
    "getUserGuiType", 
    "isClanMember", 
    "isGroupEmpty", 
    "isGroupExists", 
    "markAsBreaker", 
    "reduce", 
    "removeTags", 
    "removeUser", 
    "setClanMembersList", 
    "setOpenedGroups", 
    "setUser", 
    "switch"
  ], 
  "bases": [
    "messenger.storage.local_cache.RevCachedStorage"
  ]
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage._getCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage._getServerRevKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.formatters.chat_message.UsersStorage._setCachedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage._syncEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication

### messenger.formatters.chat_message.UsersStorage.addEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.addUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.changeEmptyGroup

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.clearBreakers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.getClanMembersIterator

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.getCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.getEmptyGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.getGroupsDict

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.getList

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.getOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.getUser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.getUserGuiType

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.isClanMember

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.isGroupEmpty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.isGroupExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.markAsBreaker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, userID, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.reduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.removeTags

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.removeUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.setClanMembersList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, members)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Clans and Team Play, Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.setOpenedGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category, name, isOpened)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.setUser

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, user)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.UsersStorage.switch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, scope)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.UsersStorage"
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message._BattleMessageBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "build", 
    "sessionProvider", 
    "setColors", 
    "setName", 
    "setText"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message._BattleMessageBuilder.build

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message._BattleMessageBuilder"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message._BattleMessageBuilder.setColors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, avatarSessionID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message._BattleMessageBuilder"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message._BattleMessageBuilder.setName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message._BattleMessageBuilder"
}

**Additional Topics:** Social Features and Communication, Battle Logic

### messenger.formatters.chat_message._BattleMessageBuilder.setText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, text)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message._BattleMessageBuilder"
}

**Additional Topics:** Social Features and Communication, Battle Logic, Localization and Text

### messenger.formatters.chat_message.escapeSmileys

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.isCurrentPlayer

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (userID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### messenger.formatters.chat_message.unicode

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

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode._formatter_field_name_split

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode._formatter_parser

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.capitalize

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.capitalize() -> unicode

Return a capitalized version of S, i.e. make the first character
have upper case and the rest lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.center

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.center(width[, fillchar]) -> unicode

Return S centered in a Unicode string of length width. Padding is
done using the specified fill character (default is a space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.count

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.count(sub[, start[, end]]) -> int

Return the number of non-overlapping occurrences of substring sub in
Unicode string S[start:end].  Optional arguments start and end are
interpreted as in slice notation.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.decode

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
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.encode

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
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.endswith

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
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.expandtabs

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.expandtabs([tabsize]) -> unicode

Return a copy of S where all tab characters are expanded using spaces.
If tabsize is not given, a tab size of 8 characters is assumed.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.find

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
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.format

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.format(*args, **kwargs) -> unicode

Return a formatted version of S, using substitutions from args and kwargs.
The substitutions are identified by braces ('{' and '}').

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.index

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.index(sub [,start [,end]]) -> int

Like S.find() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.isalnum

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalnum() -> bool

Return True if all characters in S are alphanumeric
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.isalpha

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isalpha() -> bool

Return True if all characters in S are alphabetic
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.isdecimal

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdecimal() -> bool

Return True if there are only decimal characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.isdigit

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isdigit() -> bool

Return True if all characters in S are digits
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.islower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.islower() -> bool

Return True if all cased characters in S are lowercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.isnumeric

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isnumeric() -> bool

Return True if there are only numeric characters in S,
False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.isspace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isspace() -> bool

Return True if all characters in S are whitespace
and there is at least one character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.istitle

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
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.isupper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.isupper() -> bool

Return True if all cased characters in S are uppercase and there is
at least one cased character in S, False otherwise.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.join

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.join(iterable) -> unicode

Return a string which is the concatenation of the strings in the
iterable.  The separator between elements is S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.ljust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.ljust(width[, fillchar]) -> int

Return S left-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.lower

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lower() -> unicode

Return a copy of the string S converted to lowercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.lstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.lstrip([chars]) -> unicode

Return a copy of the string S with leading whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.partition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.partition(sep) -> (head, sep, tail)

Search for the separator sep in S, and return the part before it,
the separator itself, and the part after it.  If the separator is not
found, return S and two empty strings.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.replace

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.replace(old, new[, count]) -> unicode

Return a copy of S with all occurrences of substring
old replaced by new.  If the optional argument count is
given, only the first count occurrences are replaced.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.rfind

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
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.rindex

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rindex(sub [,start [,end]]) -> int

Like S.rfind() but raise ValueError when the substring is not found.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.rjust

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rjust(width[, fillchar]) -> unicode

Return S right-justified in a Unicode string of length width. Padding is
done using the specified fill character (default is a space).

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.rpartition

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rpartition(sep) -> (head, sep, tail)

Search for the separator sep in S, starting at the end of S, and return
the part before it, the separator itself, and the part after it.  If the
separator is not found, return two empty strings and S.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.rsplit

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
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.rstrip

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.rstrip([chars]) -> unicode

Return a copy of the string S with trailing whitespace removed.
If chars is given and not None, remove characters in chars instead.
If chars is a str, it will be converted to unicode before stripping

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.split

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
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.splitlines(keepends=False) -> list of strings

Return a list of the lines in S, breaking at line boundaries.
Line breaks are not included in the resulting list unless keepends
is given and true.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.startswith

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
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.strip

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
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.swapcase

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.swapcase() -> unicode

Return a copy of S with uppercase characters converted to lowercase
and vice versa.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.title

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.title() -> unicode

Return a titlecased version of S, i.e. words start with title case
characters, all remaining cased characters have lower case.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.translate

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
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Localization and Text, Social Features and Communication

### messenger.formatters.chat_message.unicode.upper

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.upper() -> unicode

Return a copy of S converted to uppercase.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

### messenger.formatters.chat_message.unicode.zfill

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

S.zfill(width) -> unicode

Pad a numeric string S with zeros on the left, to fill a field
of the specified width. The string S is never truncated.

**Attributes and Metadata (JSON):**

{
  "owner_class": "messenger.formatters.chat_message.unicode"
}

**Additional Topics:** Social Features and Communication, Localization and Text

## Relationships

- messenger.formatters.chat_message.unicode - **INHERITS** -> __builtin__.basestring (Runtime class __bases__)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.upper (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.isnumeric (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.startswith (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.lstrip (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.rpartition (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.replace (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.isdigit (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.endswith (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.splitlines (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.expandtabs (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.strip (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.ljust (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.isdecimal (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.rjust (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.isalnum (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.rindex (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.capitalize (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.format (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.find (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.decode (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.isalpha (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.split (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.rstrip (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode._formatter_parser (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.translate (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.istitle (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.index (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.swapcase (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.islower (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.zfill (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.rsplit (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.encode (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.count (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.lower (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.join (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.center (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.partition (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.rfind (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.isspace (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode._formatter_field_name_split (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.title (Runtime class dictionary)
- messenger.formatters.chat_message.unicode - **DECLARES_METHOD** -> messenger.formatters.chat_message.unicode.isupper (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **INHERITS** -> messenger.storage.local_cache.RevCachedStorage (Runtime class __bases__)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.getGroups (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.getEmptyGroups (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.reduce (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.all (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.getGroupsDict (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.getUser (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.removeUser (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.isGroupEmpty (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.getCount (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage._getServerRevKey (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.removeTags (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.markAsBreaker (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.getOpenedGroups (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.setOpenedGroups (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.setUser (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.setClanMembersList (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.clearBreakers (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.isClanMember (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage._syncEmptyGroups (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.getUserGuiType (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage._getCachedData (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.changeEmptyGroup (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage._setCachedData (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.addUser (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.clear (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.getList (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.getClanMembersIterator (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.switch (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.isGroupExists (Runtime class dictionary)
- messenger.formatters.chat_message.UsersStorage - **DECLARES_METHOD** -> messenger.formatters.chat_message.UsersStorage.addEmptyGroup (Runtime class dictionary)
- messenger.formatters.chat_message.CommonMessageBuilder - **INHERITS** -> messenger.formatters.chat_message._BattleMessageBuilder (Runtime class __bases__)
- messenger.formatters.chat_message.CommonMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message.CommonMessageBuilder.setColors (Runtime class dictionary)
- messenger.formatters.chat_message.SquadMessageBuilder - **INHERITS** -> messenger.formatters.chat_message._BattleMessageBuilder (Runtime class __bases__)
- messenger.formatters.chat_message.SquadMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message.SquadMessageBuilder.setColors (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.chat_message.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message.LobbyMessageBuilder.getGuiType (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message.LobbyMessageBuilder.setName (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message.LobbyMessageBuilder.setGroup (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message.LobbyMessageBuilder.setText (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message.LobbyMessageBuilder.setGuiType (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message.LobbyMessageBuilder.setTime (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message.LobbyMessageBuilder.build (Runtime class dictionary)
- messenger.formatters.chat_message.LobbyMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message.LobbyMessageBuilder.getGroup (Runtime class dictionary)
- messenger.formatters.chat_message.USER_GUI_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.chat_message - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- messenger.formatters.chat_message.TeamMessageBuilder - **INHERITS** -> messenger.formatters.chat_message._BattleMessageBuilder (Runtime class __bases__)
- messenger.formatters.chat_message.TeamMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message.TeamMessageBuilder.setColors (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.chat_message.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.chat_message.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.chat_message.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.chat_message.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.chat_message.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.chat_message.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.chat_message.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.chat_message.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.chat_message.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.chat_message.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.chat_message.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.chat_message.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.TimeFormatter - **DECLARES_METHOD** -> messenger.formatters.chat_message.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.formatters.chat_message.IBattleSessionProvider.dynamic (Runtime property descriptor)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.formatters.chat_message.IBattleSessionProvider.battleCache (Runtime property descriptor)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.formatters.chat_message.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.start (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.exit (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.formatters.chat_message.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.stop (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.formatters.chat_message.IBattleSessionProvider.shared (Runtime property descriptor)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_PROPERTY** -> messenger.formatters.chat_message.IBattleSessionProvider.invitations (Runtime property descriptor)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.getCtx (Runtime class dictionary)
- messenger.formatters.chat_message.IBattleSessionProvider - **DECLARES_METHOD** -> messenger.formatters.chat_message.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- messenger.formatters.chat_message._BattleMessageBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.chat_message._BattleMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message._BattleMessageBuilder.build (Runtime class dictionary)
- messenger.formatters.chat_message._BattleMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message._BattleMessageBuilder.setName (Runtime class dictionary)
- messenger.formatters.chat_message._BattleMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message._BattleMessageBuilder.setText (Runtime class dictionary)
- messenger.formatters.chat_message._BattleMessageBuilder - **DECLARES_METHOD** -> messenger.formatters.chat_message._BattleMessageBuilder.setColors (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.getCredentials (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.getRegionCode (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.getServerSettings (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_PROPERTY** -> messenger.formatters.chat_message.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.isAccountComplete (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.getPeripheryName (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.setCredentials (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.update (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.setServerSettings (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.setAccountComplete (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.getBattlesCount (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.clear (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.getGuiCtx (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_PROPERTY** -> messenger.formatters.chat_message.ILobbyContext.collectUiStats (Runtime property descriptor)
- messenger.formatters.chat_message.ILobbyContext - **DECLARES_METHOD** -> messenger.formatters.chat_message.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- messenger.formatters.chat_message.MessengerStorageDescriptor - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- messenger.formatters.chat_message.MessengerStorageDescriptor - **DECLARES_METHOD** -> messenger.formatters.chat_message.MessengerStorageDescriptor.get (Runtime class dictionary)