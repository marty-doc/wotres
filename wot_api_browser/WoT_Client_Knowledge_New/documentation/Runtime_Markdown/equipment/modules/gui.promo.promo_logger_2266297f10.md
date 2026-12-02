# gui.promo.promo_logger

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.promo.promo_logger
- **Objects:** 102
- **Updated:** 2026-12-02 11:15:53

## Objects

### gui.promo.promo_logger

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/promo/promo_logger.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "CONST_CONTAINER", 
    "ILobbyContext", 
    "IPromoLogger", 
    "IWebController", 
    "Int32IDGenerator", 
    "PromoLogActions", 
    "PromoLogSourceType", 
    "PromoLogSubjectType", 
    "PromoLogger", 
    "PromoSendActionLogCtx", 
    "_getPlayerDatabaseID", 
    "_logger", 
    "adisp_process", 
    "dependency", 
    "getLanguageCode", 
    "isPlayerAccount", 
    "listitems", 
    "logging", 
    "partial", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.promo.promo_logger.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.promo.promo_logger.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.IPromoLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "fini", 
    "getLoggingFuture", 
    "logAction", 
    "logTeaserAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IPromoLogger.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IPromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IPromoLogger.getLoggingFuture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IPromoLogger"
}

**Additional Topics:** Logging and Diagnostics, User Interface

### gui.promo.promo_logger.IPromoLogger.logAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IPromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IPromoLogger.logTeaserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IPromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "addListener", 
    "changeState", 
    "clearClanCommonDataCache", 
    "fini", 
    "getAccessTokenData", 
    "getAccountProfile", 
    "getClanCommonData", 
    "getClanDbID", 
    "getClanDossier", 
    "getLimits", 
    "getStateID", 
    "getWebRequester", 
    "init", 
    "invalidate", 
    "isAvailable", 
    "isEnabled", 
    "isLoggedOn", 
    "isStarted", 
    "login", 
    "onStateUpdated", 
    "removeListener", 
    "requestUsers", 
    "resyncLogin", 
    "sendRequest", 
    "start", 
    "stop", 
    "updateClanCommonDataCache"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.addListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.changeState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.clearClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.getAccessTokenData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.getAccountProfile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.getClanCommonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanDbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.getClanDbID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.getClanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.getLimits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.getStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.getWebRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics, Security and Validation

### gui.promo.promo_logger.IWebController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.isLoggedOn

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.login

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.onStateUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.removeListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.requestUsers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbIDs, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.resyncLogin

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.start

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.IWebController.updateClanCommonDataCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cache)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.IWebController"
}

**Additional Topics:** Clans and Team Play, Entities and Components, User Interface, Logging and Diagnostics

### gui.promo.promo_logger.Int32IDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "currSequenceID", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.Int32IDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.promo.promo_logger.Int32IDGenerator"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.Int32IDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.Int32IDGenerator"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "CLOSED_BY_USER", 
    "GET_MOST_IMPORTANT", 
    "KILLED_BY_SYSTEM", 
    "OPEN_FROM_MENU", 
    "OPEN_FROM_TEASER", 
    "OPEN_IN_OLD", 
    "RECEIVED_WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoLogSourceType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTER_BATTLE", 
    "FIRST_LOGIN", 
    "PRMP", 
    "SSE", 
    "WGNC"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoLogSubjectType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "INDEX", 
    "PROMO_SCREEN", 
    "PROMO_SCREEN_OR_INDEX", 
    "TEASER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_PromoLogger__ANSWER_WAITING_TIME", 
    "_PromoLogger__IDGenerator", 
    "_PromoLogger__PARAMS_MAP", 
    "_PromoLogger__TEASER_PARAMS_MAP", 
    "_PromoLogger__isEnabled", 
    "_PromoLogger__lobbyContext", 
    "_PromoLogger__packData", 
    "_PromoLogger__sendDelayed", 
    "_PromoLogger__webController", 
    "fini", 
    "getLoggingFuture", 
    "logAction", 
    "logTeaserAction"
  ], 
  "bases": [
    "skeletons.gui.shared.promo.IPromoLogger"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoLogger._PromoLogger__isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoLogger._PromoLogger__packData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoLogger._PromoLogger__sendDelayed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Timers and Scheduling

### gui.promo.promo_logger.PromoLogger.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoLogger.getLoggingFuture

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

**Additional Topics:** Logging and Diagnostics, User Interface

### gui.promo.promo_logger.PromoLogger.logAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoLogger.logTeaserAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, teaserData, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.PromoLogger"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoSendActionLogCtx

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getActionData", 
    "getRequestType", 
    "isAuthorizationRequired", 
    "isCaching", 
    "isClanSyncRequired"
  ], 
  "bases": [
    "gui.wgcg.base.contexts.CommonWebRequestCtx"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoSendActionLogCtx.getActionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.PromoSendActionLogCtx"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoSendActionLogCtx.getRequestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.PromoSendActionLogCtx"
}

**Additional Topics:** Client-Server Communication, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.promo.promo_logger.PromoSendActionLogCtx.isAuthorizationRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.PromoSendActionLogCtx"
}

**Additional Topics:** User Interface, Logging and Diagnostics, Security and Validation

### gui.promo.promo_logger.PromoSendActionLogCtx.isCaching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.PromoSendActionLogCtx"
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.PromoSendActionLogCtx.isClanSyncRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.promo.promo_logger.PromoSendActionLogCtx"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Logging and Diagnostics

### gui.promo.promo_logger._getPlayerDatabaseID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics, Platform and System Integration

### gui.promo.promo_logger.getLanguageCode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (args=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics

### gui.promo.promo_logger.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.listitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (d)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.promo.promo_logger.partial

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

**Additional Topics:** User Interface, Logging and Diagnostics

## Relationships

- gui.promo.promo_logger.PromoLogActions - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.promo.promo_logger.PromoLogSourceType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.promo.promo_logger.IWebController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.invalidate (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.addListener (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.getAccountProfile (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.requestUsers (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.getClanCommonData (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.stop (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.getClanDbID (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.isLoggedOn (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.fini (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.sendRequest (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.login (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.removeListener (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.getLimits (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.isAvailable (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.getClanDossier (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.resyncLogin (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.getWebRequester (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_PROPERTY** -> gui.promo.promo_logger.IWebController.isStarted (Runtime property descriptor)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.start (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.init (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.changeState (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.getStateID (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.onStateUpdated (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.clearClanCommonDataCache (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.getAccessTokenData (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.isEnabled (Runtime class dictionary)
- gui.promo.promo_logger.IWebController - **DECLARES_METHOD** -> gui.promo.promo_logger.IWebController.updateClanCommonDataCache (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogSubjectType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.promo.promo_logger - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.promo.promo_logger.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_PROPERTY** -> gui.promo.promo_logger.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.update (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.clear (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_PROPERTY** -> gui.promo.promo_logger.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.promo.promo_logger.ILobbyContext - **DECLARES_METHOD** -> gui.promo.promo_logger.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger - **INHERITS** -> skeletons.gui.shared.promo.IPromoLogger (Runtime class __bases__)
- gui.promo.promo_logger.PromoLogger - **DECLARES_METHOD** -> gui.promo.promo_logger.PromoLogger.logTeaserAction (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger - **DECLARES_METHOD** -> gui.promo.promo_logger.PromoLogger._PromoLogger__packData (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger - **DECLARES_METHOD** -> gui.promo.promo_logger.PromoLogger.logAction (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger - **DECLARES_METHOD** -> gui.promo.promo_logger.PromoLogger.fini (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger - **DECLARES_METHOD** -> gui.promo.promo_logger.PromoLogger._PromoLogger__sendDelayed (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger - **DECLARES_METHOD** -> gui.promo.promo_logger.PromoLogger._PromoLogger__isEnabled (Runtime class dictionary)
- gui.promo.promo_logger.PromoLogger - **DECLARES_METHOD** -> gui.promo.promo_logger.PromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.promo.promo_logger.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.promo.promo_logger.IPromoLogger - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.promo.promo_logger.IPromoLogger - **DECLARES_METHOD** -> gui.promo.promo_logger.IPromoLogger.fini (Runtime class dictionary)
- gui.promo.promo_logger.IPromoLogger - **DECLARES_METHOD** -> gui.promo.promo_logger.IPromoLogger.logTeaserAction (Runtime class dictionary)
- gui.promo.promo_logger.IPromoLogger - **DECLARES_METHOD** -> gui.promo.promo_logger.IPromoLogger.logAction (Runtime class dictionary)
- gui.promo.promo_logger.IPromoLogger - **DECLARES_METHOD** -> gui.promo.promo_logger.IPromoLogger.getLoggingFuture (Runtime class dictionary)
- gui.promo.promo_logger.PromoSendActionLogCtx - **INHERITS** -> gui.wgcg.base.contexts.CommonWebRequestCtx (Runtime class __bases__)
- gui.promo.promo_logger.PromoSendActionLogCtx - **DECLARES_METHOD** -> gui.promo.promo_logger.PromoSendActionLogCtx.getRequestType (Runtime class dictionary)
- gui.promo.promo_logger.PromoSendActionLogCtx - **DECLARES_METHOD** -> gui.promo.promo_logger.PromoSendActionLogCtx.isAuthorizationRequired (Runtime class dictionary)
- gui.promo.promo_logger.PromoSendActionLogCtx - **DECLARES_METHOD** -> gui.promo.promo_logger.PromoSendActionLogCtx.isClanSyncRequired (Runtime class dictionary)
- gui.promo.promo_logger.PromoSendActionLogCtx - **DECLARES_METHOD** -> gui.promo.promo_logger.PromoSendActionLogCtx.isCaching (Runtime class dictionary)
- gui.promo.promo_logger.PromoSendActionLogCtx - **DECLARES_METHOD** -> gui.promo.promo_logger.PromoSendActionLogCtx.getActionData (Runtime class dictionary)
- gui.promo.promo_logger.Int32IDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.promo.promo_logger.Int32IDGenerator - **DECLARES_PROPERTY** -> gui.promo.promo_logger.Int32IDGenerator.currSequenceID (Runtime property descriptor)
- gui.promo.promo_logger.Int32IDGenerator - **DECLARES_METHOD** -> gui.promo.promo_logger.Int32IDGenerator.next (Runtime class dictionary)
- gui.promo.promo_logger - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.promo.promo_logger.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.promo.promo_logger.CONST_CONTAINER - **DECLARES_METHOD** -> gui.promo.promo_logger.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.promo.promo_logger.CONST_CONTAINER - **DECLARES_METHOD** -> gui.promo.promo_logger.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.promo.promo_logger.CONST_CONTAINER - **DECLARES_METHOD** -> gui.promo.promo_logger.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.promo.promo_logger.CONST_CONTAINER - **DECLARES_METHOD** -> gui.promo.promo_logger.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.promo.promo_logger.CONST_CONTAINER - **DECLARES_METHOD** -> gui.promo.promo_logger.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.promo.promo_logger.CONST_CONTAINER - **DECLARES_METHOD** -> gui.promo.promo_logger.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.promo.promo_logger - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.promo.promo_logger - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.promo.promo_logger - **IMPORTS** -> BigWorld (Runtime module namespace reference)