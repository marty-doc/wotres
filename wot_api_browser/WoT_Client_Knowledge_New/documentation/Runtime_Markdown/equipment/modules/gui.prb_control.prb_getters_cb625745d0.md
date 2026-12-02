# gui.prb_control.prb_getters

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.prb_control.prb_getters
- **Objects:** 101
- **Updated:** 2026-12-02 11:15:47

## Objects

### gui.prb_control.prb_getters

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/prb_control/prb_getters.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "ACCOUNT_ATTR", 
    "ARENA_GUI_TYPE", 
    "BigWorld", 
    "DEFAULT_LANGUAGE", 
    "IGameSessionController", 
    "ILobbyContext", 
    "IS_DEVELOPMENT", 
    "MAX_VEHICLE_LEVEL", 
    "PREBATTLE_ROLE", 
    "PREBATTLE_TYPE", 
    "PREBATTLE_TYPE_NAMES", 
    "QUEUE_TYPE", 
    "SoftException", 
    "TYPE_CHECKING", 
    "_ARENA_GUI_TYPE_BY_PRB_TYPE", 
    "_ARENA_GUI_TYPE_BY_QUEUE_TYPE", 
    "_PRB_TO_QUEUE", 
    "areSpecBattlesHidden", 
    "dependency", 
    "g_playerEvents", 
    "getArenaGUIType", 
    "getBattleID", 
    "getClassLevelLimits", 
    "getClientPrebattle", 
    "getClientUnitBrowser", 
    "getClientUnitMgr", 
    "getCreatorFullName", 
    "getLevelLimits", 
    "getMaxSizeLimits", 
    "getNationsLimits", 
    "getPrebattleAutoInvites", 
    "getPrebattleID", 
    "getPrebattleLocalizedData", 
    "getPrebattleProps", 
    "getPrebattleRosters", 
    "getPrebattleSettings", 
    "getPrebattleTeamStates", 
    "getPrebattleType", 
    "getPrebattleTypeName", 
    "getQueueType", 
    "getQueueTypeFromEntityType", 
    "getQueueTypeFromPrbEntity", 
    "getTotalLevelLimits", 
    "getTrainingBattleRoundLimits", 
    "getUnit", 
    "getUnitMgrID", 
    "hasModalEntity", 
    "hasOpenTeamRoles", 
    "isBattleSession", 
    "isDevTraining", 
    "isEpicTraining", 
    "isParentControlActivated", 
    "isPrebattleSettingsReceived", 
    "isTraining", 
    "makePrebattleSettings"
  ]
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.ACCOUNT_ATTR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ADMIN", 
    "ALPHA", 
    "AOGAS", 
    "ARENA_CHANGE", 
    "BATTLE_TYPE_CHANGE", 
    "CBETA", 
    "CHAT_ADMIN", 
    "CLAN", 
    "DAILY_BONUS_1", 
    "DAILY_BONUS_2", 
    "DAILY_MULTIPLIED_XP", 
    "EXCLUDED_FROM_FAIRPLAY", 
    "IGR_BASE", 
    "IGR_PREMIUM", 
    "MERCENARY", 
    "NEWBIE_FEATURES_DISABLED", 
    "OBETA", 
    "OUT_OF_SESSION_WALLET", 
    "PAYMENTS", 
    "PREMIUM", 
    "RANDOM_BATTLES", 
    "RATING", 
    "ROAMING", 
    "STATISTICS", 
    "SUSPENDED", 
    "USER_INFO"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_CHAT_SETTING_SUPPORTED", 
    "BATTLE_ROYALE", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMP7_RANGE", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EPIC_RANGE", 
    "EPIC_TRAINING", 
    "EVENT_BATTLES", 
    "FALLOUT", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "FUN_RANDOM_RANGE", 
    "GRINCH", 
    "LAST_STAND", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NON_DESERTION_ARENAS", 
    "RANDOM", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REPLAY_DISABLE_RANGE", 
    "RTS", 
    "RTS_BOOTCAMP", 
    "RTS_TRAINING", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "STRONGHOLD_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "VOIP_SUPPORTED", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.DEFAULT_LANGUAGE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

en

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.IGameSessionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "battlesCount", 
    "getCurfewBlockTime", 
    "getDailyPlayTimeLeft", 
    "getKickAtTime", 
    "getParentControlNotificationMeta", 
    "getWeeklyPlayTimeLeft", 
    "incBattlesCounter", 
    "isAdult", 
    "isNonFriendPrivateMessagesForbidden", 
    "isParentControlActive", 
    "isParentControlEnabled", 
    "isPlayTimeBlock", 
    "isPrivateMessagesForbidden", 
    "isSessionStartedThisDay", 
    "lastBanMsg", 
    "onClientNotify", 
    "onNewDayNotify", 
    "onNotifyTimeTillKick", 
    "onParentControlNotify", 
    "onPremiumNotify", 
    "onPremiumTypeChanged", 
    "onTimeTillBan", 
    "privateMessagesRestrictionReason", 
    "sessionDuration", 
    "sessionStartedAt"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.battlesCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.getCurfewBlockTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.getDailyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.getKickAtTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.getParentControlNotificationMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.prb_control.prb_getters.IGameSessionController.getWeeklyPlayTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.incBattlesCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.isAdult

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.isNonFriendPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### gui.prb_control.prb_getters.IGameSessionController.isParentControlActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.isParentControlEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.isPlayTimeBlock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.isPrivateMessagesForbidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.isSessionStartedThisDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.lastBanMsg

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.privateMessagesRestrictionReason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.sessionDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.IGameSessionController.sessionStartedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.IGameSessionController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.prb_control.prb_getters.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.prb_control.prb_getters.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.prb_control.prb_getters.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.prb_control.prb_getters.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.prb_control.prb_getters.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.prb_control.prb_getters.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.prb_control.prb_getters.PREBATTLE_ROLE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ASSIGNMENT_1", 
    "ASSIGNMENT_1_2", 
    "ASSIGNMENT_2", 
    "CHANGE_ARENA", 
    "CHANGE_ARENA_VOIP", 
    "CHANGE_COMMENT", 
    "CHANGE_DIVISION", 
    "CHANGE_GAMEPLAYSMASK", 
    "INVITE", 
    "KICK_1", 
    "KICK_2", 
    "OPEN_CLOSE", 
    "SEE_1", 
    "SEE_2", 
    "SELF_ASSIGNMENT_1", 
    "SELF_ASSIGNMENT_2", 
    "SQUAD_CREATOR", 
    "SQUAD_DEFAULT", 
    "TEAM_READY_1", 
    "TEAM_READY_2", 
    "TRAINING_CREATOR", 
    "TRAINING_DEFAULT"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.PREBATTLE_TYPE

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

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.QUEUE_TYPE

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

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.prb_getters.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.prb_control.prb_getters.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.areSpecBattlesHidden

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.g_playerEvents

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

**Additional Topics:** Events and Handlers, User Interface

### gui.prb_control.prb_getters.getArenaGUIType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType=, queueType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.getBattleID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.getClassLevelLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (teamLimits, classType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.getClientPrebattle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface

### gui.prb_control.prb_getters.getClientUnitBrowser

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.prb_control.prb_getters.getClientUnitMgr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.prb_control.prb_getters.getCreatorFullName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.getLevelLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (teamLimits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.getMaxSizeLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (teamLimits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.getNationsLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (teamLimits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.getPrebattleAutoInvites

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Social Features and Communication

### gui.prb_control.prb_getters.getPrebattleID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.getPrebattleLocalizedData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (extraData=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.getPrebattleProps

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prebattle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.getPrebattleRosters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prebattle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Matchmaker and Matchmaking

### gui.prb_control.prb_getters.getPrebattleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prebattle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.prb_getters.getPrebattleTeamStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prebattle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.getPrebattleType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prebattle=, settings=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.getPrebattleTypeName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.getQueueType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.prb_control.prb_getters.getQueueTypeFromEntityType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prebattleType=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.prb_getters.getQueueTypeFromPrbEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbEntity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.prb_control.prb_getters.getTotalLevelLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (teamLimits)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.getTrainingBattleRoundLimits

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (accountAttrs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### gui.prb_control.prb_getters.getUnit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (safe=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.getUnitMgrID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.hasModalEntity

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.prb_control.prb_getters.hasOpenTeamRoles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settings)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.isBattleSession

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settings=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.prb_control.prb_getters.isDevTraining

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.prb_getters.isEpicTraining

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settings=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.prb_getters.isParentControlActivated

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.prb_control.prb_getters.isPrebattleSettingsReceived

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prebattle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

### gui.prb_control.prb_getters.isTraining

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settings=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### gui.prb_control.prb_getters.makePrebattleSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settings=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.prb_control.prb_getters - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.prb_control.prb_getters.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.update (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.clear (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.prb_control.prb_getters.ILobbyContext - **DECLARES_METHOD** -> gui.prb_control.prb_getters.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.prb_control.prb_getters.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.prb_control.prb_getters.IGameSessionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.IGameSessionController.sessionDuration (Runtime property descriptor)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.prb_getters.IGameSessionController.incBattlesCounter (Runtime class dictionary)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.IGameSessionController.isPrivateMessagesForbidden (Runtime property descriptor)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.IGameSessionController.privateMessagesRestrictionReason (Runtime property descriptor)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.IGameSessionController.isPlayTimeBlock (Runtime property descriptor)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.prb_getters.IGameSessionController.getParentControlNotificationMeta (Runtime class dictionary)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.prb_getters.IGameSessionController.getKickAtTime (Runtime class dictionary)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.prb_getters.IGameSessionController.getWeeklyPlayTimeLeft (Runtime class dictionary)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.prb_getters.IGameSessionController.isSessionStartedThisDay (Runtime class dictionary)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.IGameSessionController.isParentControlActive (Runtime property descriptor)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.prb_getters.IGameSessionController.getCurfewBlockTime (Runtime class dictionary)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.IGameSessionController.battlesCount (Runtime property descriptor)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.IGameSessionController.isNonFriendPrivateMessagesForbidden (Runtime property descriptor)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.IGameSessionController.sessionStartedAt (Runtime property descriptor)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.IGameSessionController.lastBanMsg (Runtime property descriptor)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_METHOD** -> gui.prb_control.prb_getters.IGameSessionController.getDailyPlayTimeLeft (Runtime class dictionary)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.IGameSessionController.isParentControlEnabled (Runtime property descriptor)
- gui.prb_control.prb_getters.IGameSessionController - **DECLARES_PROPERTY** -> gui.prb_control.prb_getters.IGameSessionController.isAdult (Runtime property descriptor)
- gui.prb_control.prb_getters - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.prb_control.prb_getters - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)