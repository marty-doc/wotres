# notification.NotificationListView

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/notification.NotificationListView
- **Objects:** 302
- **Updated:** 2026-12-02 11:22:05

## Objects

### notification.NotificationListView

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/notification/NotificationListView.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BaseNotificationView", 
    "IGuiLoader", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPromoController", 
    "IWinbackController", 
    "LIST_SCROLL_STEP_FACTOR", 
    "LOG_ERROR", 
    "MESSENGER", 
    "NOTIFICATIONS_CONSTANTS", 
    "NOTIFICATION_STATE", 
    "NotificationGroup", 
    "NotificationListView", 
    "NotificationMVC", 
    "NotificationsListMeta", 
    "R", 
    "RES_ICONS", 
    "TOOLTIPS", 
    "TimeFormatter", 
    "_ms", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "dynamicNotificationRegister", 
    "icons", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.BaseNotificationView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_getFlashID", 
    "_getNotificationID", 
    "cleanUp", 
    "setModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.BaseNotificationView._getFlashID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificationInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.BaseNotificationView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.BaseNotificationView._getNotificationID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flashId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.BaseNotificationView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.BaseNotificationView.cleanUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.BaseNotificationView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.BaseNotificationView.setModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.BaseNotificationView"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### notification.NotificationListView.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### notification.NotificationListView.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### notification.NotificationListView.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### notification.NotificationListView.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### notification.NotificationListView.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### notification.NotificationListView.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### notification.NotificationListView.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Resources and Configuration, Social Features and Communication

### notification.NotificationListView.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### notification.NotificationListView.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Localization and Text, Platform and System Integration

### notification.NotificationListView.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### notification.NotificationListView.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Logging and Diagnostics, Social Features and Communication

### notification.NotificationListView.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Platform and System Integration, Social Features and Communication

### notification.NotificationListView.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Social Features and Communication

### notification.NotificationListView.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### notification.NotificationListView.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### notification.NotificationListView.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### notification.NotificationListView.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### notification.NotificationListView.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### notification.NotificationListView.IPromoController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "getPromoCount", 
    "getUrlWithAuthParams", 
    "isActive", 
    "isPromoOpen", 
    "isTeaserOpen", 
    "onNewTeaserReceived", 
    "onPromoCountChanged", 
    "onTeaserClosed", 
    "onTeaserShown", 
    "setNewTeaserData", 
    "setUnreadPromoCount", 
    "showFieldPost", 
    "showLastTeaserPromo", 
    "showPromo", 
    "subscribePresenter", 
    "unsubscribePresenter"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IPromoController.getPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IPromoController.getUrlWithAuthParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Security and Validation, Social Features and Communication

### notification.NotificationListView.IPromoController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IPromoController.isPromoOpen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IPromoController.isTeaserOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IPromoController.setNewTeaserData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IPromoController.setUnreadPromoCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IPromoController.showFieldPost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IPromoController.showLastTeaserPromo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IPromoController.showPromo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IPromoController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IPromoController.subscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IPromoController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.IPromoController.unsubscribePresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presentCb)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IPromoController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.IWinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### notification.NotificationListView.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### notification.NotificationListView.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### notification.NotificationListView.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### notification.NotificationListView.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### notification.NotificationListView.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### notification.NotificationListView.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### notification.NotificationListView.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Social Features and Communication

### notification.NotificationListView.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### notification.NotificationListView.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "notification.NotificationListView.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### notification.NotificationListView.LIST_SCROLL_STEP_FACTOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

10

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.MESSENGER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1328, 
  "attribute_names": [
    "BATTLE_HISTORY_DOWNMESSAGE", 
    "BATTLE_HISTORY_HEADER", 
    "BATTLE_HISTORY_LATESTMESSAGE", 
    "BATTLE_HISTORY_TITLE", 
    "BATTLE_HISTORY_UPMESSAGE", 
    "BATTLE_RECEIVERS_CHATISLOCKED", 
    "BATTLE_RECEIVERS_CHATISLOCKEDCOUNTRYCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDOTHERCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDPARENTALCONTROLTOOLTIP", 
    "BATTLE_RECEIVERS_CHATISLOCKEDTOOLTIP", 
    "BATTLE_RECEIVERS_COMMON", 
    "BATTLE_RECEIVERS_SQUAD", 
    "BATTLE_RECEIVERS_TEAM", 
    "BATTLE_TOOLTIPS_CANCEL", 
    "BATTLE_TOOLTIPS_CHANGERECEIVER", 
    "BATTLE_TOOLTIPS_DEFAULT", 
    "BATTLE_TOOLTIPS_DURINGCHAT", 
    "BATTLE_TOOLTIPS_MUTEPLAYER", 
    "BATTLE_TOOLTIPS_SEND", 
    "BATTLE_TOOLTIPS_STARTCHAT", 
    "BATTLE_TOOLTIPS_TOXICMESSAGE", 
    "BATTLE_TOOLTIPS_USINGCHAT", 
    "BATTLE_TOOLTIPS_WITHSQUAD", 
    "BATTLE_UNKNOWN_ALLY", 
    "BATTLE_UNKNOWN_ENEMY", 
    "CHAT_ACTION_BROADCAST_BATTLE_MESSAGE", 
    "CHAT_ACTION_BROADCAST_UNIT_MESSAGE", 
    "CHAT_ACTION_ENUM", 
    "CHAT_ACTION_FIND_USERS_BY_NAME", 
    "CHAT_ACTION_GET_VOIP_CREDENTIALS", 
    "CHAT_ERROR_CANNOT_BAN_ONESELF", 
    "CHAT_ERROR_ENUM", 
    "CHAT_ERROR_GENERIC_ERROR", 
    "CHAT_ERROR_IS_BUSY", 
    "CHAT_ERROR_NOT_ALLOWED", 
    "CHAT_ERROR_NOT_READY", 
    "CHAT_ERROR_USER_NOT_FOUND", 
    "CHAT_ERROR_WRONG_ARGS", 
    "CHAT_KOREAMESSAGE_CURFEW", 
    "CHAT_KOREAMESSAGE_DAILYLIMIT", 
    "CHAT_KOREAMESSAGE_WEEKLYLIMIT", 
    "CHAT_PARENTCONTROLMESSAGE_TIMELIMIT", 
    "CHAT_PERSONALMESSAGE_WARNINGBODY", 
    "CHAT_PERSONALMESSAGE_WARNINGHEAD", 
    "CHAT_POSTBATTLESHARING_LABEL", 
    "CHAT_TOXICMESSAGES_BLOCKEDMESSAGE", 
    "CLIENT_ACTION_ADD_FRIEND", 
    "CLIENT_ACTION_ADD_GROUP", 
    "CLIENT_ACTION_ADD_IGNORED", 
    "CLIENT_ACTION_APPROVE_FRIENDSHIP", 
    "CLIENT_ACTION_CANCEL_FRIENDSHIP", 
    "CLIENT_ACTION_CHANGE_GROUP", 
    "CLIENT_ACTION_CREATE_USER_ROOM", 
    "CLIENT_ACTION_ENUM", 
    "CLIENT_ACTION_FIND_USERS_BY_PREFIX", 
    "CLIENT_ACTION_JOIN_USER_ROOM", 
    "CLIENT_ACTION_LEAVE_USER_ROOM", 
    "CLIENT_ACTION_REMOVE_FRIEND", 
    "CLIENT_ACTION_REMOVE_IGNORED", 
    "CLIENT_ACTION_REMOVE_NOTE", 
    "CLIENT_ACTION_RQ_FRIENDSHIP", 
    "CLIENT_ACTION_RQ_HISTORY", 
    "CLIENT_ACTION_SEARCH_USER_ROOM", 
    "CLIENT_ACTION_SEND_MESSAGE", 
    "CLIENT_ACTION_SET_MUTE", 
    "CLIENT_ACTION_SET_NOTE", 
    "CLIENT_ACTION_UNSET_MUTE", 
    "CLIENT_BATTLE_ROYALE_SQUAD_DISABLEVOIP", 
    "CLIENT_COMMENDATIONS_COMMS_MUTUAL", 
    "CLIENT_COMMENDATIONS_COMMS_RECEIVED", 
    "CLIENT_COMMENDATIONS_COMMS_SENT", 
    "CLIENT_COMP7_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_ALLIES", 
    "CLIENT_DYNSQUAD_CREATED_ENEMIES", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_OWNER_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_CREATED_RECRUIT_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_DISABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_ENABLEVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_SPECIFYVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_MYSELF_WITHOUTVOIP", 
    "CLIENT_DYNSQUAD_INVITEACCEPTED_USER", 
    "CLIENT_DYNSQUAD_INVITERECEIVED", 
    "CLIENT_DYNSQUAD_INVITERECEIVED_ANONYMIZED", 
    "CLIENT_DYNSQUAD_INVITESENT", 
    "CLIENT_ERRORS_COMMANDINCOOLDOWN_SUSPENDEDTEXT", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN", 
    "CLIENT_ERROR_ACTION_IN_COOLDOWN_WO_PERIOD", 
    "CLIENT_ERROR_BROADCASTINCOOLDOWN", 
    "CLIENT_ERROR_CHANNEL_ENUM", 
    "CLIENT_ERROR_CHANNEL_LIMIT_REACHED", 
    "CLIENT_ERROR_CHANNEL_NAME_ALREADY_EXISTS", 
    "CLIENT_ERROR_CHANNEL_NAME_EMPTY", 
    "CLIENT_ERROR_CHANNEL_NAME_INVALID", 
    "CLIENT_ERROR_CHANNEL_PASSWORDS_NOT_EQUALS", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_EMPTY", 
    "CLIENT_ERROR_CHANNEL_PASSWORD_INVALID", 
    "CLIENT_ERROR_CHANNEL_RETYPE_EMPTY", 
    "CLIENT_ERROR_CHANNEL_RETYPE_INVALID", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_LIMITED", 
    "CLIENT_ERROR_COMMANDINCOOLDOWN_UNLIMITED", 
    "CLIENT_ERROR_COMMAND_GENERIC_ERROR", 
    "CLIENT_ERROR_COMMAND_IN_COOLDOWN_WO_NAME", 
    "CLIENT_ERROR_COMMAND_NOT_SUPPORTED", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_PERIOD", 
    "CLIENT_ERROR_COMMAND_WRONG_BAN_TYPE", 
    "CLIENT_ERROR_COMMAND_WRONG_PLAYER_NAME", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_BLOCK_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_CONTACT_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ENUM", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_APPROVED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_CANCELED", 
    "CLIENT_ERROR_CONTACT_FRIENDSHIP_RQ_PROCESS", 
    "CLIENT_ERROR_CONTACT_GROUP_EMPTY", 
    "CLIENT_ERROR_CONTACT_GROUP_EXISTS", 
    "CLIENT_ERROR_CONTACT_GROUP_INVALID_NAME", 
    "CLIENT_ERROR_CONTACT_GROUP_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_MUTED_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_NOTE_EMPTY", 
    "CLIENT_ERROR_CONTACT_NOTE_NOT_FOUND", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_EXISTS", 
    "CLIENT_ERROR_CONTACT_ROSTER_ITEM_NOT_FOUND", 
    "CLIENT_ERROR_LIMIT_CHANNEL_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_ENUM", 
    "CLIENT_ERROR_LIMIT_GROUP_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_MAX_BLOCK_ITEMS", 
    "CLIENT_ERROR_LIMIT_MAX_GROUP", 
    "CLIENT_ERROR_LIMIT_MAX_ROSTER_ITEMS", 
    "CLIENT_ERROR_LIMIT_NOTE_INVALID_LENGTH", 
    "CLIENT_ERROR_LIMIT_PWD_INVALID_LENGTH", 
    "CLIENT_ERROR_SHARED_DBID_INVALID", 
    "CLIENT_ERROR_SHARED_ENUM", 
    "CLIENT_ERROR_SHARED_GENERIC", 
    "CLIENT_ERROR_SHARED_LOCKED", 
    "CLIENT_ERROR_SHARED_NAME_EMPTY", 
    "CLIENT_ERROR_SHARED_NAME_INVALID", 
    "CLIENT_ERROR_SHARED_NOT_CONNECTED", 
    "CLIENT_ERROR_SHARED_NOT_SUPPORTED", 
    "CLIENT_ERROR_SHARED_TRY_LATER", 
    "CLIENT_ERROR_SHARED_WAITING_BEFORE_START", 
    "CLIENT_ERROR_SHARED_WRONG_ARGS", 
    "CLIENT_INFORMATION_ADDTOFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_ADDTOTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_EMPTYSEARCHRESULT_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMFRIENDS_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_REMOVEFROMTMPIGNORED_MESSAGE", 
    "CLIENT_INFORMATION_SETMUTED_MESSAGE", 
    "CLIENT_INFORMATION_UNSETMUTED_MESSAGE", 
    "CLIENT_WARNING_AFKWARNING_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_EMPTYUSERSEARCHTOKEN_TITLE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_MESSAGE", 
    "CLIENT_WARNING_INVALIDUSERSEARCHTOKEN_TITLE", 
    "COMMAND_ACCEPTINVITE", 
    "COMMAND_ADDFRIEND", 
    "COMMAND_ADDIGNORED", 
    "COMMAND_BROADCAST", 
    "COMMAND_CREATECHATCHANNEL", 
    "COMMAND_CREATEINVITE", 
    "COMMAND_CREATEPRIVATE", 
    "COMMAND_FINDCHATCHANNELS", 
    "COMMAND_FINDUSER", 
    "COMMAND_GETACTIVEINVITES", 
    "COMMAND_GETARCHIVEINVITES", 
    "COMMAND_GETMEMBERSCOUNT", 
    "COMMAND_LEAVECHATCHANNEL", 
    "COMMAND_REJECTINVITE", 
    "COMMAND_REMOVEFRIEND", 
    "COMMAND_REMOVEIGNORED", 
    "COMMAND_REQUESTCHATCHANNELMEMBERS", 
    "COMMAND_REQUESTSYSTEMCHATCHANNELS", 
    "COMMAND_SETMUTED", 
    "COMMAND_SUCCESS_ENUM", 
    "COMMAND_SUCCESS_USERBAN", 
    "COMMAND_SUCCESS_USERUNBAN", 
    "COMMAND_UNSETMUTED", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_CREATEGROUPVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_GROUPDELETEVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_GROUPRENAMEVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_MANAGEGROUPVIEW_TOOLTIPS_INPUT", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_ADD_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_SEARCH_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_BTNS_SEARCH_HEADER", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_SEARCHCREDENTIALS_BODY", 
    "CONTACTS_SEARCHVIEW_TOOLTIPS_SEARCHDISABLED_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_APPLY_HEADER", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE_BODY", 
    "CONTACTS_SETTINGSVIEW_TOOLTIPS_BTNS_CLOSE_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_ADDGROUP_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_ADDGROUP_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_EXTERNALSEARCH_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_EXTERNALSEARCH_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_SEARCH_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_SEARCH_HEADER", 
    "CONTACTS_TOOLTIPS_BTNS_SETTINGS_BODY", 
    "CONTACTS_TOOLTIPS_BTNS_SETTINGS_HEADER", 
    "CONTACTS_TOOLTIPS_SEARCHINPUT_CREDENTIALS", 
    "CUSTOM_CLIENT_ACTION_ADMIN_CHAT_COMMAND", 
    "DIALOGS_BSCHANNEL_CONTEXT_KICKPLAYER", 
    "DIALOGS_CHANNELS_BUTTONS_CLOSE", 
    "DIALOGS_CHANNELS_BUTTONS_CREATE", 
    "DIALOGS_CHANNELS_BUTTONS_SEARCHANDJOIN", 
    "DIALOGS_CHANNELS_TITLE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_BUTTONS_CONNECT", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_ERRORS_INVALIDPASSWORD_MESSAGE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_ERRORS_INVALIDPASSWORD_TITLE", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_INFO", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_PASSWORD", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_LABELS_WARRNING", 
    "DIALOGS_CONNECTINGTOSECURECHANNEL_TITLE", 
    "DIALOGS_CONTACTS_BUTTONS_CLOSE", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOCLAN", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOFRIENDS", 
    "DIALOGS_CONTACTS_CONTACT_ADDTOIGNORED", 
    "DIALOGS_CONTACTS_CONTACT_COPYTOCLIPBORAD", 
    "DIALOGS_CONTACTS_CONTACT_CREATEPRIVATECHANNEL", 
    "DIALOGS_CONTACTS_CONTACT_MONEYTRANSFER", 
    "DIALOGS_CONTACTS_CONTACT_REMOVEFROMFRIENDS", 
    "DIALOGS_CONTACTS_CONTACT_REMOVEFROMIGNORED", 
    "DIALOGS_CONTACTS_CONTACT_USERINFO", 
    "DIALOGS_CONTACTS_GROUP_SORTBYNAME", 
    "DIALOGS_CONTACTS_GROUP_SORTBYSTATUS", 
    "DIALOGS_CONTACTS_TITLE", 
    "DIALOGS_CONTACTS_TREE_CLAN", 
    "DIALOGS_CONTACTS_TREE_FRIENDS", 
    "DIALOGS_CONTACTS_TREE_FRIENDSHIP_REQUEST", 
    "DIALOGS_CONTACTS_TREE_IGNORED", 
    "DIALOGS_CONTACTS_TREE_MUTED", 
    "DIALOGS_CREATECHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_CREATECHANNEL_BUTTONS_CREATE", 
    "DIALOGS_CREATECHANNEL_LABELS_AUTONAME", 
    "DIALOGS_CREATECHANNEL_LABELS_FILLPASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_NAME", 
    "DIALOGS_CREATECHANNEL_LABELS_PASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_RETYPEPASSWORD", 
    "DIALOGS_CREATECHANNEL_LABELS_USEPASSWORD", 
    "DIALOGS_CREATECHANNEL_TITLE", 
    "DIALOGS_EVENTSQUAD_VEHICLE", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFY", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFYMULTITEAM", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLENOTIFYRANGE", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_DOMINATION_MAX", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_DOMINATION_MIN", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLESREQUIRED_STEELHUNTING", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES_DOMINATION", 
    "DIALOGS_FALLOUTSQUADCHANNEL_VEHICLES_STEELHUNTING", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_CLOSE", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_JOIN", 
    "DIALOGS_SEARCHCHANNEL_BUTTONS_SEARCH", 
    "DIALOGS_SEARCHCHANNEL_LABELS_RESULT", 
    "DIALOGS_SEARCHCHANNEL_LABELS_SEARCH", 
    "DIALOGS_SEARCHCHANNEL_TITLE", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_ADDTOFRIENDS", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_ADDTOIGNORED", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_CLOSE", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_SEARCH", 
    "DIALOGS_SEARCHCONTACT_BUTTONS_USERINFO", 
    "DIALOGS_SEARCHCONTACT_LABELS_RESULT", 
    "DIALOGS_SEARCHCONTACT_LABELS_SEARCH", 
    "DIALOGS_SEARCHCONTACT_TITLE", 
    "DIALOGS_SERVICECHANNEL_TITLE", 
    "DIALOGS_SIMPLESQUAD_EPICBATTLE_VEHICLERESTRICTION", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_BATTLEROYALEHINT", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_EPICBATTLEFORMATIONRESTRICTION", 
    "DIALOGS_SQUADCHANNEL_HEADERMSG_EVENTFORMATIONRESTRICTION"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Social Features and Communication, User Interface

### notification.NotificationListView.MESSENGER.chat_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationListView.MESSENGER.chat_error

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationListView.MESSENGER.client_action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, User Interface

### notification.NotificationListView.MESSENGER.client_error_channel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, User Interface

### notification.NotificationListView.MESSENGER.client_error_contact

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.MESSENGER"
}

**Additional Topics:** Social Features and Communication

### notification.NotificationListView.MESSENGER.client_error_limit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, User Interface

### notification.NotificationListView.MESSENGER.client_error_shared

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, User Interface

### notification.NotificationListView.MESSENGER.command_success

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.MESSENGER"
}

**Additional Topics:** Social Features and Communication, User Interface

### notification.NotificationListView.MESSENGER.currencyUpdateSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, operationName, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.MESSENGER"
}

**Additional Topics:** Social Features and Communication, User Interface, Progression and Economy

### notification.NotificationListView.MESSENGER.listview_emptylist

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.MESSENGER"
}

**Additional Topics:** Social Features and Communication, User Interface

### notification.NotificationListView.MESSENGER.personalMissionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.MESSENGER"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication, User Interface, Localization and Text

### notification.NotificationListView.MESSENGER.server_error_user_room_creation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.MESSENGER"
}

**Additional Topics:** Social Features and Communication, Client-Server Communication, User Interface

### notification.NotificationListView.NOTIFICATIONS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "TAB_INFO", 
    "TAB_INVITES", 
    "TAB_OFFERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NOTIFICATION_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "LIST", 
    "POPUPS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_NotificationListView__getEmptyListMsg", 
    "_NotificationListView__getListVO", 
    "_NotificationListView__getMessagesList", 
    "_NotificationListView__guiLoader", 
    "_NotificationListView__itemsCache", 
    "_NotificationListView__makeTabItemVO", 
    "_NotificationListView__onNotificationReceived", 
    "_NotificationListView__onNotificationRemoved", 
    "_NotificationListView__onNotificationUpdated", 
    "_NotificationListView__onServerSettingsChange", 
    "_NotificationListView__openPromoScreen", 
    "_NotificationListView__promoController", 
    "_NotificationListView__setInitData", 
    "_NotificationListView__setNotificationList", 
    "_NotificationListView__updateCounters", 
    "_NotificationListView__updateWinbackPromo", 
    "_NotificationListView__winbackController", 
    "_dispose", 
    "_lobbyContext", 
    "_populate", 
    "getMessageActualTime", 
    "onCheckNewsClick", 
    "onClickAction", 
    "onGroupChange", 
    "registerGFNotification"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.NotificationsListMeta.NotificationsListMeta", 
    "notification.BaseNotificationView.BaseNotificationView"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__getEmptyListMsg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasMessages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__getListVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notificaton)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__getMessagesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__makeTabItemVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId, label, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__onNotificationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__onNotificationRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, groupID, countOnce)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__onNotificationUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, notification, isStateChanged)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__openPromoScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__setInitData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__setNotificationList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__updateCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** Statistics and Analytics, User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._NotificationListView__updateWinbackPromo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView.getMessageActualTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView.onCheckNewsClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView.onClickAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView.onGroupChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationListView.registerGFNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, gfViewName, isPopUp, linkageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationListView"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "as_appendMessageS", 
    "as_setCheckNewsBtnEnabledS", 
    "as_setInitDataS", 
    "as_setIsNewsBlockEnabledS", 
    "as_setMessagesListS", 
    "as_setProgressiveRewardEnabledS", 
    "as_updateCountersS", 
    "as_updateMessageS", 
    "getMessageActualTime", 
    "onCheckNewsClick", 
    "onClickAction", 
    "onGroupChange", 
    "registerGFNotification"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.as_appendMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.as_setCheckNewsBtnEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.as_setIsNewsBlockEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.as_setMessagesListS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.as_setProgressiveRewardEnabledS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.as_updateCountersS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, counts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** Statistics and Analytics, User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.as_updateMessageS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, messageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.getMessageActualTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.onCheckNewsClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.onClickAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, typeID, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.onGroupChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.NotificationsListMeta.registerGFNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, alias, gfViewName, isPopUp, linkageData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.NotificationsListMeta"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Social Features and Communication

### notification.NotificationListView.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### notification.NotificationListView.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Social Features and Communication, User Interface

### notification.NotificationListView.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** File System and Packages, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### notification.NotificationListView.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### notification.NotificationListView.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### notification.NotificationListView.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### notification.NotificationListView.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, File System and Packages, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Missions and Objectives, User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### notification.NotificationListView.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### notification.NotificationListView.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Resources and Configuration, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, File System and Packages, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Store and Purchases

### notification.NotificationListView.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### notification.NotificationListView.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Missions and Objectives, Social Features and Communication

### notification.NotificationListView.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.RES_ICONS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Social Features and Communication, Battle Logic, User Interface

### notification.NotificationListView.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Ballistics and Shells, User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Crew and Skills, User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### notification.NotificationListView.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** Vehicles, User Interface, Social Features and Communication

### notification.NotificationListView.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TOOLTIPS"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication, Vehicles

### notification.NotificationListView.TimeFormatter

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

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TimeFormatter.getActualMsgTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TimeFormatter.getLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TimeFormatter.getLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TimeFormatter.getMessageEmptyFormatU

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TimeFormatter.getMessageLongDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TimeFormatter.getMessageLongTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TimeFormatter.getMessageShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TimeFormatter.getMessageTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TimeFormatter.getShortDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TimeFormatter.getShortDatetimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TimeFormatter.getShortTimeDateFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.TimeFormatter.getShortTimeFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, time)

**Attributes and Metadata (JSON):**

{
  "owner_class": "notification.NotificationListView.TimeFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### notification.NotificationListView.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication

### notification.NotificationListView.dynamicNotificationRegister

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, component, alias, gfViewName, isPopUp, linkageData, onDone)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- notification.NotificationListView.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.roleForSkill (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getAwardBody (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.level (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.crewRole (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- notification.NotificationListView.TOOLTIPS - **DECLARES_METHOD** -> notification.NotificationListView.TOOLTIPS.template_all_short (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.onCheckNewsClick (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.getMessageActualTime (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.onGroupChange (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.onClickAction (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.as_setIsNewsBlockEnabledS (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.as_setCheckNewsBtnEnabledS (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.registerGFNotification (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.as_appendMessageS (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.as_updateMessageS (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.as_updateCountersS (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.as_setInitDataS (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.as_setProgressiveRewardEnabledS (Runtime class dictionary)
- notification.NotificationListView.NotificationsListMeta - **DECLARES_METHOD** -> notification.NotificationListView.NotificationsListMeta.as_setMessagesListS (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.boosterIconPath (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getResource (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getFilterNation (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getTokenImage (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getMapPath (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getSeasonImage (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getLevelIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getFilterLevel (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getNationFlag (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getBonusIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- notification.NotificationListView.RES_ICONS - **DECLARES_METHOD** -> notification.NotificationListView.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- notification.NotificationListView.NOTIFICATIONS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationListView.MESSENGER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationListView.MESSENGER - **DECLARES_METHOD** -> notification.NotificationListView.MESSENGER.client_action (Runtime class dictionary)
- notification.NotificationListView.MESSENGER - **DECLARES_METHOD** -> notification.NotificationListView.MESSENGER.client_error_limit (Runtime class dictionary)
- notification.NotificationListView.MESSENGER - **DECLARES_METHOD** -> notification.NotificationListView.MESSENGER.client_error_shared (Runtime class dictionary)
- notification.NotificationListView.MESSENGER - **DECLARES_METHOD** -> notification.NotificationListView.MESSENGER.chat_action (Runtime class dictionary)
- notification.NotificationListView.MESSENGER - **DECLARES_METHOD** -> notification.NotificationListView.MESSENGER.personalMissionText (Runtime class dictionary)
- notification.NotificationListView.MESSENGER - **DECLARES_METHOD** -> notification.NotificationListView.MESSENGER.chat_error (Runtime class dictionary)
- notification.NotificationListView.MESSENGER - **DECLARES_METHOD** -> notification.NotificationListView.MESSENGER.server_error_user_room_creation (Runtime class dictionary)
- notification.NotificationListView.MESSENGER - **DECLARES_METHOD** -> notification.NotificationListView.MESSENGER.client_error_contact (Runtime class dictionary)
- notification.NotificationListView.MESSENGER - **DECLARES_METHOD** -> notification.NotificationListView.MESSENGER.currencyUpdateSelect (Runtime class dictionary)
- notification.NotificationListView.MESSENGER - **DECLARES_METHOD** -> notification.NotificationListView.MESSENGER.client_error_channel (Runtime class dictionary)
- notification.NotificationListView.MESSENGER - **DECLARES_METHOD** -> notification.NotificationListView.MESSENGER.command_success (Runtime class dictionary)
- notification.NotificationListView.MESSENGER - **DECLARES_METHOD** -> notification.NotificationListView.MESSENGER.listview_emptylist (Runtime class dictionary)
- notification.NotificationListView.NOTIFICATION_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationListView.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationListView.IGuiLoader - **DECLARES_PROPERTY** -> notification.NotificationListView.IGuiLoader.entitiesFactory (Runtime property descriptor)
- notification.NotificationListView.IGuiLoader - **DECLARES_PROPERTY** -> notification.NotificationListView.IGuiLoader.scale (Runtime property descriptor)
- notification.NotificationListView.IGuiLoader - **DECLARES_PROPERTY** -> notification.NotificationListView.IGuiLoader.resourceManager (Runtime property descriptor)
- notification.NotificationListView.IGuiLoader - **DECLARES_PROPERTY** -> notification.NotificationListView.IGuiLoader.uiLogger (Runtime property descriptor)
- notification.NotificationListView.IGuiLoader - **DECLARES_PROPERTY** -> notification.NotificationListView.IGuiLoader.formatters (Runtime property descriptor)
- notification.NotificationListView.IGuiLoader - **DECLARES_METHOD** -> notification.NotificationListView.IGuiLoader.fini (Runtime class dictionary)
- notification.NotificationListView.IGuiLoader - **DECLARES_METHOD** -> notification.NotificationListView.IGuiLoader.init (Runtime class dictionary)
- notification.NotificationListView.IGuiLoader - **DECLARES_PROPERTY** -> notification.NotificationListView.IGuiLoader.layoutManager (Runtime property descriptor)
- notification.NotificationListView.IGuiLoader - **DECLARES_PROPERTY** -> notification.NotificationListView.IGuiLoader.windowsManager (Runtime property descriptor)
- notification.NotificationListView.IGuiLoader - **DECLARES_PROPERTY** -> notification.NotificationListView.IGuiLoader.systemLocale (Runtime property descriptor)
- notification.NotificationListView.IGuiLoader - **DECLARES_PROPERTY** -> notification.NotificationListView.IGuiLoader.tutorial (Runtime property descriptor)
- notification.NotificationListView.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- notification.NotificationListView.IItemsCache - **DECLARES_PROPERTY** -> notification.NotificationListView.IItemsCache.waitForSync (Runtime property descriptor)
- notification.NotificationListView.IItemsCache - **DECLARES_PROPERTY** -> notification.NotificationListView.IItemsCache.items (Runtime property descriptor)
- notification.NotificationListView.IItemsCache - **DECLARES_PROPERTY** -> notification.NotificationListView.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- notification.NotificationListView.IItemsCache - **DECLARES_METHOD** -> notification.NotificationListView.IItemsCache.update (Runtime class dictionary)
- notification.NotificationListView.IItemsCache - **DECLARES_METHOD** -> notification.NotificationListView.IItemsCache.fini (Runtime class dictionary)
- notification.NotificationListView.IItemsCache - **DECLARES_METHOD** -> notification.NotificationListView.IItemsCache.init (Runtime class dictionary)
- notification.NotificationListView.IItemsCache - **DECLARES_METHOD** -> notification.NotificationListView.IItemsCache.onDisconnected (Runtime class dictionary)
- notification.NotificationListView.IPromoController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.NotificationListView.IPromoController - **DECLARES_METHOD** -> notification.NotificationListView.IPromoController.setUnreadPromoCount (Runtime class dictionary)
- notification.NotificationListView.IPromoController - **DECLARES_METHOD** -> notification.NotificationListView.IPromoController.showPromo (Runtime class dictionary)
- notification.NotificationListView.IPromoController - **DECLARES_METHOD** -> notification.NotificationListView.IPromoController.setNewTeaserData (Runtime class dictionary)
- notification.NotificationListView.IPromoController - **DECLARES_PROPERTY** -> notification.NotificationListView.IPromoController.isPromoOpen (Runtime property descriptor)
- notification.NotificationListView.IPromoController - **DECLARES_METHOD** -> notification.NotificationListView.IPromoController.showLastTeaserPromo (Runtime class dictionary)
- notification.NotificationListView.IPromoController - **DECLARES_METHOD** -> notification.NotificationListView.IPromoController.subscribePresenter (Runtime class dictionary)
- notification.NotificationListView.IPromoController - **DECLARES_METHOD** -> notification.NotificationListView.IPromoController.isTeaserOpen (Runtime class dictionary)
- notification.NotificationListView.IPromoController - **DECLARES_METHOD** -> notification.NotificationListView.IPromoController.unsubscribePresenter (Runtime class dictionary)
- notification.NotificationListView.IPromoController - **DECLARES_METHOD** -> notification.NotificationListView.IPromoController.getUrlWithAuthParams (Runtime class dictionary)
- notification.NotificationListView.IPromoController - **DECLARES_METHOD** -> notification.NotificationListView.IPromoController.isActive (Runtime class dictionary)
- notification.NotificationListView.IPromoController - **DECLARES_METHOD** -> notification.NotificationListView.IPromoController.getPromoCount (Runtime class dictionary)
- notification.NotificationListView.IPromoController - **DECLARES_METHOD** -> notification.NotificationListView.IPromoController.showFieldPost (Runtime class dictionary)
- notification.NotificationListView - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- notification.NotificationListView.NotificationListView - **INHERITS** -> gui.Scaleform.daapi.view.meta.NotificationsListMeta.NotificationsListMeta (Runtime class __bases__)
- notification.NotificationListView.NotificationListView - **INHERITS** -> notification.BaseNotificationView.BaseNotificationView (Runtime class __bases__)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView.onCheckNewsClick (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__updateWinbackPromo (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView.onGroupChange (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__onNotificationRemoved (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__onNotificationReceived (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__updateCounters (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView.registerGFNotification (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._populate (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._dispose (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView.getMessageActualTime (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__makeTabItemVO (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__setInitData (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__setNotificationList (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView.onClickAction (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__getListVO (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__openPromoScreen (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__getEmptyListMsg (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__onServerSettingsChange (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__getMessagesList (Runtime class dictionary)
- notification.NotificationListView.NotificationListView - **DECLARES_METHOD** -> notification.NotificationListView.NotificationListView._NotificationListView__onNotificationUpdated (Runtime class dictionary)
- notification.NotificationListView.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- notification.NotificationListView.IWinbackController - **DECLARES_METHOD** -> notification.NotificationListView.IWinbackController.parseOfferToken (Runtime class dictionary)
- notification.NotificationListView.IWinbackController - **DECLARES_METHOD** -> notification.NotificationListView.IWinbackController.isFinished (Runtime class dictionary)
- notification.NotificationListView.IWinbackController - **DECLARES_PROPERTY** -> notification.NotificationListView.IWinbackController.winbackPromoURL (Runtime property descriptor)
- notification.NotificationListView.IWinbackController - **DECLARES_METHOD** -> notification.NotificationListView.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- notification.NotificationListView.IWinbackController - **DECLARES_METHOD** -> notification.NotificationListView.IWinbackController.getQuestType (Runtime class dictionary)
- notification.NotificationListView.IWinbackController - **DECLARES_METHOD** -> notification.NotificationListView.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- notification.NotificationListView.IWinbackController - **DECLARES_METHOD** -> notification.NotificationListView.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- notification.NotificationListView.IWinbackController - **DECLARES_METHOD** -> notification.NotificationListView.IWinbackController.getQuestIdx (Runtime class dictionary)
- notification.NotificationListView.IWinbackController - **DECLARES_PROPERTY** -> notification.NotificationListView.IWinbackController.winbackConfig (Runtime property descriptor)
- notification.NotificationListView.IWinbackController - **DECLARES_METHOD** -> notification.NotificationListView.IWinbackController.isEnabled (Runtime class dictionary)
- notification.NotificationListView.IWinbackController - **DECLARES_PROPERTY** -> notification.NotificationListView.IWinbackController.winbackQuests (Runtime property descriptor)
- notification.NotificationListView.IWinbackController - **DECLARES_METHOD** -> notification.NotificationListView.IWinbackController.isWinbackQuest (Runtime class dictionary)
- notification.NotificationListView.IWinbackController - **DECLARES_METHOD** -> notification.NotificationListView.IWinbackController.isPromoEnabled (Runtime class dictionary)
- notification.NotificationListView.IWinbackController - **DECLARES_METHOD** -> notification.NotificationListView.IWinbackController.isModeAvailable (Runtime class dictionary)
- notification.NotificationListView.IWinbackController - **DECLARES_METHOD** -> notification.NotificationListView.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- notification.NotificationListView.NotificationGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationListView.TimeFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationListView.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationListView.TimeFormatter.getLongDatetimeFormat (Runtime class dictionary)
- notification.NotificationListView.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationListView.TimeFormatter.getActualMsgTimeStr (Runtime class dictionary)
- notification.NotificationListView.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationListView.TimeFormatter.getShortTimeDateFormat (Runtime class dictionary)
- notification.NotificationListView.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationListView.TimeFormatter.getLongTimeFormat (Runtime class dictionary)
- notification.NotificationListView.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationListView.TimeFormatter.getMessageShortDateFormat (Runtime class dictionary)
- notification.NotificationListView.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationListView.TimeFormatter.getShortDatetimeFormat (Runtime class dictionary)
- notification.NotificationListView.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationListView.TimeFormatter.getMessageLongTimeFormat (Runtime class dictionary)
- notification.NotificationListView.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationListView.TimeFormatter.getMessageEmptyFormatU (Runtime class dictionary)
- notification.NotificationListView.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationListView.TimeFormatter.getShortDateFormat (Runtime class dictionary)
- notification.NotificationListView.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationListView.TimeFormatter.getShortTimeFormat (Runtime class dictionary)
- notification.NotificationListView.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationListView.TimeFormatter.getMessageLongDatetimeFormat (Runtime class dictionary)
- notification.NotificationListView.TimeFormatter - **DECLARES_METHOD** -> notification.NotificationListView.TimeFormatter.getMessageTimeFormat (Runtime class dictionary)
- notification.NotificationListView - **IMPORTS** -> typing (Runtime module namespace reference)
- notification.NotificationListView.BaseNotificationView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationListView.BaseNotificationView - **DECLARES_METHOD** -> notification.NotificationListView.BaseNotificationView.cleanUp (Runtime class dictionary)
- notification.NotificationListView.BaseNotificationView - **DECLARES_METHOD** -> notification.NotificationListView.BaseNotificationView.setModel (Runtime class dictionary)
- notification.NotificationListView.BaseNotificationView - **DECLARES_METHOD** -> notification.NotificationListView.BaseNotificationView._getNotificationID (Runtime class dictionary)
- notification.NotificationListView.BaseNotificationView - **DECLARES_METHOD** -> notification.NotificationListView.BaseNotificationView._getFlashID (Runtime class dictionary)
- notification.NotificationListView - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- notification.NotificationListView - **IMPORTS** -> notification.NotificationMVC (Runtime module namespace reference)
- notification.NotificationListView.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.getCredentials (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.getRegionCode (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.getServerSettings (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_PROPERTY** -> notification.NotificationListView.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.isAccountComplete (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.getPeripheryName (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.setCredentials (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.update (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.setServerSettings (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.setAccountComplete (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.getBattlesCount (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.clear (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.getGuiCtx (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- notification.NotificationListView.ILobbyContext - **DECLARES_PROPERTY** -> notification.NotificationListView.ILobbyContext.collectUiStats (Runtime property descriptor)
- notification.NotificationListView.ILobbyContext - **DECLARES_METHOD** -> notification.NotificationListView.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)