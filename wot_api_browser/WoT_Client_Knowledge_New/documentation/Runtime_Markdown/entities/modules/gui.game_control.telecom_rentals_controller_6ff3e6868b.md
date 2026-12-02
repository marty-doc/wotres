# gui.game_control.telecom_rentals_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.telecom_rentals_controller
- **Objects:** 55
- **Updated:** 2026-12-02 11:05:32

## Objects

### gui.game_control.telecom_rentals_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/telecom_rentals_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BigWorld", 
    "ILobbyContext", 
    "ISystemMessages", 
    "ITelecomRentalsNotificationController", 
    "PARTNERSHIP_BLOCKED_TOKEN_NAME", 
    "R", 
    "SystemMessages", 
    "TELECOM_RENTALS_CONFIG", 
    "TelecomRentalsNotificationController", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "settings"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.telecom_rentals_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.telecom_rentals_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.telecom_rentals_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.telecom_rentals_controller.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.telecom_rentals_controller.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.telecom_rentals_controller.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.telecom_rentals_controller.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.telecom_rentals_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.telecom_rentals_controller.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.telecom_rentals_controller.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.game_control.telecom_rentals_controller.ITelecomRentalsNotificationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "processSwitchNotifications"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.telecom_rentals_controller.ITelecomRentalsNotificationController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.ITelecomRentalsNotificationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.telecom_rentals_controller.PARTNERSHIP_BLOCKED_TOKEN_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom_partnership_blocked_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_control.telecom_rentals_controller.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.telecom_rentals_controller.TELECOM_RENTALS_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

telecom_rentals_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_TelecomRentalsNotificationController__onTokensUpdate", 
    "_lobbyContext", 
    "_onServerSettingsChange", 
    "_showNotification", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyStarted", 
    "processSwitchNotifications"
  ], 
  "bases": [
    "skeletons.gui.game_control.ITelecomRentalsNotificationController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController._TelecomRentalsNotificationController__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController._showNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msgType, title, body)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.telecom_rentals_controller.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

## Relationships

- gui.game_control.telecom_rentals_controller - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)
- gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController - **INHERITS** -> skeletons.gui.game_control.ITelecomRentalsNotificationController (Runtime class __bases__)
- gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController._TelecomRentalsNotificationController__onTokensUpdate (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController._showNotification (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController.onDisconnected (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController._onServerSettingsChange (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.TelecomRentalsNotificationController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ITelecomRentalsNotificationController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.telecom_rentals_controller.ITelecomRentalsNotificationController - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ITelecomRentalsNotificationController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.telecom_rentals_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ISystemMessages.init (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ISystemMessages - **DECLARES_PROPERTY** -> gui.game_control.telecom_rentals_controller.ISystemMessages.proto (Runtime property descriptor)
- gui.game_control.telecom_rentals_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ISystemMessages.destroy (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.telecom_rentals_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.game_control.telecom_rentals_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.game_control.telecom_rentals_controller - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.game_control.telecom_rentals_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.telecom_rentals_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.telecom_rentals_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.telecom_rentals_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.telecom_rentals_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)