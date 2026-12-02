# gui.prb_control.formatters.invites

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.formatters.invites
- **Objects:** 121
- **Updated:** 2026-12-02 11:15:42

## Objects

### gui.prb_control.formatters.invites

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/formatters/invites.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "AutoInviteTextFormatter", 
    "CONST_CONTAINER", 
    "ILobbyContext", 
    "IWinbackController", 
    "InviteFormatter", 
    "PRB_INVITE_STATE", 
    "PREBATTLE_LEAVE_PREFIX", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_NAMES", 
    "PrbAutoInviteInfo", 
    "PrbExternalBattleInviteHtmlTextFormatter", 
    "PrbInviteHtmlTextFormatter", 
    "PrbInviteTitleFormatter", 
    "QUEUE_LEAVE_PREFIX", 
    "QUEUE_TYPE", 
    "QUEUE_TYPE_NAMES", 
    "R", 
    "_PRB_INVITE_PART_KEYS", 
    "_PrbInviteInfo", 
    "_PrbInvitePart", 
    "_R_INVITES", 
    "_formatInvite", 
    "_logger", 
    "backport", 
    "collectPrbInviteHtmlFormatter", 
    "dependency", 
    "getAcceptNotAllowedText", 
    "getLeaveOrChangeText", 
    "getModeNameKwargs", 
    "getPrbInviteHtmlFormatter", 
    "getPrbInviteStateName", 
    "getPrbName", 
    "getPreQueueName", 
    "getPrebattleFullDescription", 
    "getPrebattleStartTimeString", 
    "htmlEscape", 
    "logging", 
    "makeHtmlString", 
    "passCensor", 
    "prbAutoInvitesProperty", 
    "prbDispatcherProperty", 
    "prbInvitesProperty", 
    "registerPrbInvitesHtmlFormatter"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.AutoInviteTextFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getNote", 
    "getText", 
    "prbAutoInvites", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.InviteFormatter"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.AutoInviteTextFormatter.getNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.AutoInviteTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.AutoInviteTextFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.AutoInviteTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.AutoInviteTextFormatter.prbAutoInvites

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.AutoInviteTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.AutoInviteTextFormatter.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.AutoInviteTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.CONST_CONTAINER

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

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.CONST_CONTAINER"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext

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

### gui.prb_control.formatters.invites.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.formatters.invites.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.formatters.invites.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.prb_control.formatters.invites.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.prb_control.formatters.invites.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.IWinbackController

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

### gui.prb_control.formatters.invites.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.prb_control.formatters.invites.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.prb_control.formatters.invites.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### gui.prb_control.formatters.invites.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### gui.prb_control.formatters.invites.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### gui.prb_control.formatters.invites.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.prb_control.formatters.invites.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication, Store and Purchases

### gui.prb_control.formatters.invites.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, Social Features and Communication

### gui.prb_control.formatters.invites.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.IWinbackController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Social Features and Communication

### gui.prb_control.formatters.invites.InviteFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getCtx", 
    "getNote", 
    "getText"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.InviteFormatter.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.InviteFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.InviteFormatter.getNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.InviteFormatter"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.InviteFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.InviteFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PRB_INVITE_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ACCEPTED", 
    "DECLINED", 
    "ERROR", 
    "EXPIRED", 
    "OLD_MAPPING", 
    "PENDING", 
    "POSTPONED", 
    "REVOKED", 
    "getFromNewState", 
    "getFromOldState"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.PRB_INVITE_STATE.getFromNewState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PRB_INVITE_STATE"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.PRB_INVITE_STATE.getFromOldState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PRB_INVITE_STATE"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.PREBATTLE_LEAVE_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

PREBATTLE_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.PrbAutoInviteInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "as_dict", 
    "getID", 
    "getTitle", 
    "prbAutoInvites"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites._PrbInviteInfo"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.PrbAutoInviteInfo.as_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbAutoInviteInfo"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.PrbAutoInviteInfo.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbAutoInviteInfo"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.PrbAutoInviteInfo.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbAutoInviteInfo"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.PrbAutoInviteInfo.prbAutoInvites

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.PrbAutoInviteInfo"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.PrbExternalBattleInviteHtmlTextFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getComment"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
  ]
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbExternalBattleInviteHtmlTextFormatter.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbExternalBattleInviteHtmlTextFormatter"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_getTitle", 
    "canAcceptInvite", 
    "getComment", 
    "getIconName", 
    "getIconPath", 
    "getNote", 
    "getState", 
    "getText", 
    "getTitle", 
    "getWarning", 
    "prbDispatcher", 
    "prbInvites", 
    "updateTooltips"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.InviteFormatter"
  ]
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter._getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.canAcceptInvite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getComment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getIconPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** File System and Packages, User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getNote

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Logging and Diagnostics, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.prbInvites

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.updateTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invite, canAccept, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteTitleFormatter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getText"
  ], 
  "bases": [
    "gui.prb_control.formatters.invites.InviteFormatter"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.PrbInviteTitleFormatter.getText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites.PrbInviteTitleFormatter"
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.QUEUE_LEAVE_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

QUEUE_

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Social Features and Communication

### gui.prb_control.formatters.invites.QUEUE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "ALL", 
    "BASE_ON_DEQUEUE", 
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANIES", 
    "EPIC", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOMS", 
    "RANDOM_NP2", 
    "RANKED", 
    "REMOVED", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BOOTCAMP", 
    "SPEC_BATTLE", 
    "STORY_MODE", 
    "STRONGHOLD_UNITS", 
    "TOURNAMENT_UNITS", 
    "UNITS", 
    "UNIT_ASSEMBLER", 
    "UNKNOWN", 
    "VOLUNTEERS", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Social Features and Communication

### gui.prb_control.formatters.invites.R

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

### gui.prb_control.formatters.invites._PrbInviteInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_dict"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites._PrbInviteInfo.as_dict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.formatters.invites._PrbInviteInfo"
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites._PrbInvitePart

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "COMMENT", 
    "NOTE", 
    "STATE", 
    "TITLE", 
    "TITLE_CREATOR_NAME", 
    "WARNING"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites._R_INVITES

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

### gui.prb_control.formatters.invites._formatInvite

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Social Features and Communication

### gui.prb_control.formatters.invites.collectPrbInviteHtmlFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.getAcceptNotAllowedText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.getLeaveOrChangeText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Social Features and Communication

### gui.prb_control.formatters.invites.getModeNameKwargs

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.getPrbInviteHtmlFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (invite)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.getPrbInviteStateName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (state)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.getPrbName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.getPreQueueName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking, Social Features and Communication

### gui.prb_control.formatters.invites.getPrebattleFullDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extraData=, escapeHtml=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.getPrebattleStartTimeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (startTime)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.htmlEscape

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.passCensor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (text)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.prbAutoInvitesProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.prbDispatcherProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.prbInvitesProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### gui.prb_control.formatters.invites.registerPrbInvitesHtmlFormatter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbTypes, formatterCls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- gui.prb_control.formatters.invites._PrbInviteInfo - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.formatters.invites._PrbInviteInfo - **DECLARES_METHOD** -> gui.prb_control.formatters.invites._PrbInviteInfo.as_dict (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbExternalBattleInviteHtmlTextFormatter - **INHERITS** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter (Runtime class __bases__)
- gui.prb_control.formatters.invites.PrbExternalBattleInviteHtmlTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbExternalBattleInviteHtmlTextFormatter.getComment (Runtime class dictionary)
- gui.prb_control.formatters.invites.prbDispatcherProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.prb_control.formatters.invites - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.prb_control.formatters.invites.PrbAutoInviteInfo - **INHERITS** -> gui.prb_control.formatters.invites._PrbInviteInfo (Runtime class __bases__)
- gui.prb_control.formatters.invites.PrbAutoInviteInfo - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbAutoInviteInfo.getID (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbAutoInviteInfo - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbAutoInviteInfo.getTitle (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbAutoInviteInfo - **DECLARES_PROPERTY** -> gui.prb_control.formatters.invites.PrbAutoInviteInfo.prbAutoInvites (Runtime property descriptor)
- gui.prb_control.formatters.invites.PrbAutoInviteInfo - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbAutoInviteInfo.as_dict (Runtime class dictionary)
- gui.prb_control.formatters.invites.PRB_INVITE_STATE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.formatters.invites.PRB_INVITE_STATE - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PRB_INVITE_STATE.getFromOldState (Runtime class dictionary)
- gui.prb_control.formatters.invites.PRB_INVITE_STATE - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PRB_INVITE_STATE.getFromNewState (Runtime class dictionary)
- gui.prb_control.formatters.invites.prbInvitesProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.prb_control.formatters.invites.AutoInviteTextFormatter - **INHERITS** -> gui.prb_control.formatters.invites.InviteFormatter (Runtime class __bases__)
- gui.prb_control.formatters.invites.AutoInviteTextFormatter - **DECLARES_PROPERTY** -> gui.prb_control.formatters.invites.AutoInviteTextFormatter.prbDispatcher (Runtime property descriptor)
- gui.prb_control.formatters.invites.AutoInviteTextFormatter - **DECLARES_PROPERTY** -> gui.prb_control.formatters.invites.AutoInviteTextFormatter.prbAutoInvites (Runtime property descriptor)
- gui.prb_control.formatters.invites.AutoInviteTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.AutoInviteTextFormatter.getText (Runtime class dictionary)
- gui.prb_control.formatters.invites.AutoInviteTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.AutoInviteTextFormatter.getNote (Runtime class dictionary)
- gui.prb_control.formatters.invites - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.prb_control.formatters.invites.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.formatters.invites.CONST_CONTAINER - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- gui.prb_control.formatters.invites.CONST_CONTAINER - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- gui.prb_control.formatters.invites.CONST_CONTAINER - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.CONST_CONTAINER.getIterator (Runtime class dictionary)
- gui.prb_control.formatters.invites.CONST_CONTAINER - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.CONST_CONTAINER.hasValue (Runtime class dictionary)
- gui.prb_control.formatters.invites.CONST_CONTAINER - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.CONST_CONTAINER.ALL (Runtime class dictionary)
- gui.prb_control.formatters.invites.CONST_CONTAINER - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.CONST_CONTAINER.hasKey (Runtime class dictionary)
- gui.prb_control.formatters.invites.InviteFormatter - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.formatters.invites.InviteFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.InviteFormatter.getCtx (Runtime class dictionary)
- gui.prb_control.formatters.invites.InviteFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.InviteFormatter.getText (Runtime class dictionary)
- gui.prb_control.formatters.invites.InviteFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.InviteFormatter.getNote (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **INHERITS** -> gui.prb_control.formatters.invites.InviteFormatter (Runtime class __bases__)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getIconPath (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getState (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getIconName (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_PROPERTY** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.prbInvites (Runtime property descriptor)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.canAcceptInvite (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getNote (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.updateTooltips (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getText (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter._getTitle (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_PROPERTY** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.prbDispatcher (Runtime property descriptor)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getTitle (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getComment (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbInviteHtmlTextFormatter.getWarning (Runtime class dictionary)
- gui.prb_control.formatters.invites.PrbInviteTitleFormatter - **INHERITS** -> gui.prb_control.formatters.invites.InviteFormatter (Runtime class __bases__)
- gui.prb_control.formatters.invites.PrbInviteTitleFormatter - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.PrbInviteTitleFormatter.getText (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.IWinbackController.parseOfferToken (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.IWinbackController.isFinished (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_PROPERTY** -> gui.prb_control.formatters.invites.IWinbackController.winbackPromoURL (Runtime property descriptor)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.IWinbackController.getQuestType (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.IWinbackController.getQuestIdx (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_PROPERTY** -> gui.prb_control.formatters.invites.IWinbackController.winbackConfig (Runtime property descriptor)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.IWinbackController.isEnabled (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_PROPERTY** -> gui.prb_control.formatters.invites.IWinbackController.winbackQuests (Runtime property descriptor)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.IWinbackController.isWinbackQuest (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.IWinbackController.isPromoEnabled (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.IWinbackController.isModeAvailable (Runtime class dictionary)
- gui.prb_control.formatters.invites.IWinbackController - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- gui.prb_control.formatters.invites - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.formatters.invites - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.prb_control.formatters.invites._PrbInvitePart - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.prb_control.formatters.invites.prbAutoInvitesProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.prb_control.formatters.invites.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.formatters.invites.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.formatters.invites.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.formatters.invites.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.formatters.invites.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)