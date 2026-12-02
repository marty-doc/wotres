# gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:31

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/header_helpers/quest_flags.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "BaseQuestFlag", 
    "BattleQuestsFlag", 
    "ElenQuestsFlag", 
    "HANGAR_HEADER_QUESTS", 
    "IConnectionManager", 
    "IEventBoardController", 
    "ILimitedUIController", 
    "IMapboxController", 
    "IMarathonEventsController", 
    "IQuestsController", 
    "IQuestsFlag", 
    "IRankedBattlesController", 
    "LUI_RULES", 
    "LabelState", 
    "MENU", 
    "MapboxQuestsFlag", 
    "MarathonQuestsFlag", 
    "R", 
    "RANKED_DAILY_GROUP_ID", 
    "RES_ICONS", 
    "RankedQuestsFlag", 
    "ServicesLocator", 
    "TOOLTIPS", 
    "TOOLTIPS_CONSTANTS", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getActiveQuestLabel", 
    "headerQuestFormatterVo", 
    "icons", 
    "logging", 
    "makeString", 
    "setHideDoneFilter", 
    "showMissionsCategories", 
    "showMissionsElen", 
    "showMissionsMapboxProgression", 
    "showMissionsMarathon", 
    "viewvalues", 
    "wrapQuestGroup"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_QUEST_TYPE", 
    "isFlagSuitable"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag.isFlagSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_QUEST_TYPE", 
    "_getLabelAndFlagType", 
    "_getQuests", 
    "_limitedUIController", 
    "_questController", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag._getLabelAndFlagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalCount, completedQuests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag._getQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag.formatQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ElenQuestsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ElenQuestsFlag__connectionMgr", 
    "_ElenQuestsFlag__eventsController", 
    "_QUEST_TYPE", 
    "formatQuests", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ElenQuestsFlag.formatQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ElenQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ElenQuestsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ElenQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.HANGAR_HEADER_QUESTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "HANGAR_QUEST_FLAG_LINKAGE", 
    "QUEST_GROUP_BATTLE_PASS", 
    "QUEST_GROUP_COMMON", 
    "QUEST_GROUP_EVENTS", 
    "QUEST_GROUP_MARATHON", 
    "QUEST_GROUP_PERSONAL", 
    "QUEST_GROUP_RANKED_DAILY", 
    "QUEST_TYPE_BATTLE_ROYALE", 
    "QUEST_TYPE_COMMON", 
    "QUEST_TYPE_EVENT", 
    "QUEST_TYPE_MAPBOX", 
    "QUEST_TYPE_MARATHON", 
    "QUEST_TYPE_PERSONAL_PM2", 
    "QUEST_TYPE_PERSONAL_REGULAR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "areaID", 
    "availableHosts", 
    "checkClientServerVersions", 
    "connectionMethod", 
    "databaseID", 
    "disconnect", 
    "initiateConnection", 
    "isAvailablePeriphery", 
    "isConnected", 
    "isDisconnected", 
    "isStandalone", 
    "lastLoginName", 
    "loginName", 
    "onConnected", 
    "onDisconnected", 
    "onKickWhileLoginReceived", 
    "onKickedFromServer", 
    "onLoggedOn", 
    "onPeripheryRoutingGroupUpdated", 
    "onQueued", 
    "onRejected", 
    "peripheryID", 
    "peripheryRoutingGroup", 
    "serverUserName", 
    "serverUserNameShort", 
    "setKickedFromServer", 
    "setLastLogin", 
    "setPeripheryRoutingGroup", 
    "stopRetryConnection", 
    "url"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.areaID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.availableHosts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.checkClientServerVersions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientVersion, serverVersion)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

**Additional Topics:** Client-Server Communication

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.connectionMethod

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.databaseID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.disconnect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.initiateConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, password, serverName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.isAvailablePeriphery

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.isConnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.isDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.isStandalone

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.lastLoginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.loginName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.peripheryID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.peripheryRoutingGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.serverUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.serverUserNameShort

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.setKickedFromServer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, kickReasonType, expiryTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.setLastLogin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, email)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.setPeripheryRoutingGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, routingGroup, availableHosts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.stopRetryConnection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.url

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "cleanEventsData", 
    "getEvents", 
    "getEventsSettingsData", 
    "getHangarFlag", 
    "getHangarFlagData", 
    "getLeaderboard", 
    "getMyEventsTopData", 
    "getMyLeaderboardInfo", 
    "getPlayerEventsData", 
    "getPlayerProgression", 
    "hasEvents", 
    "isElenQuestsStatusWrong", 
    "joinEvent", 
    "leaveEvent", 
    "updateHangarFlag"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.cleanEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getEventsSettingsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getHangarFlagData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getLeaderboard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getMyEventsTopData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getMyLeaderboardInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getPlayerEventsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getPlayerProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.hasEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.isElenQuestsStatusWrong

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentEvent)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.joinEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.leaveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.updateHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "getAllAvailableQuests", 
    "getCurrentModeQuestsForVehicle", 
    "getFirstAvailableQuest", 
    "getInventoryVehicles", 
    "getQuestForVehicle", 
    "getQuestGroups", 
    "isAnyQuestAvailable", 
    "isNewbiePlayer"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.getAllAvailableQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.getCurrentModeQuestsForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.getFirstAvailableQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.getInventoryVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.getQuestForVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.getQuestGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.isAnyQuestAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.isNewbiePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "formatQuests", 
    "isFlagSuitable", 
    "showQuestsInfo"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag.formatQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag.isFlagSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 82, 
  "attribute_names": [
    "awardWindowShouldBeShown", 
    "clearRankedWelcomeCallback", 
    "clearWebOpenPageCtx", 
    "doActionOnEntryPointClick", 
    "getAlertBlock", 
    "getAwardTypeByPoints", 
    "getBonusBattlesMultiplier", 
    "getClientBonusBattlesCount", 
    "getClientEfficiency", 
    "getClientEfficiencyDiff", 
    "getClientMaxRank", 
    "getClientRank", 
    "getClientSeasonInfo", 
    "getClientSeasonInfoUpdateTime", 
    "getClientShields", 
    "getCompensation", 
    "getCompletedYearQuest", 
    "getCurrentDivision", 
    "getCurrentPointToCrystalRate", 
    "getCurrentRank", 
    "getDailyBattleQuests", 
    "getDivision", 
    "getDivisions", 
    "getEntitlementEvents", 
    "getExpectedSeasons", 
    "getLeagueRewards", 
    "getMaxPossibleRank", 
    "getMaxRank", 
    "getQualificationQuests", 
    "getQuestsForRank", 
    "getRank", 
    "getRankChangeStatus", 
    "getRankDisplayInfoForBattle", 
    "getRankedWelcomeCallback", 
    "getRanksChain", 
    "getRanksChainExt", 
    "getRanksChanges", 
    "getRanksTops", 
    "getSoundManager", 
    "getStatsComposer", 
    "getSuitableVehicleLevels", 
    "getTotalQualificationBattles", 
    "getWebOpenPageCtx", 
    "getWebSeasonProvider", 
    "getYearAwardsPointsMap", 
    "getYearLBSize", 
    "getYearLBState", 
    "getYearRewardCount", 
    "getYearRewardPoints", 
    "getYearRewards", 
    "hasPrimeTimesNextDayLeft", 
    "hasPrimeTimesTotalLeft", 
    "hasSpecialSeason", 
    "hasSuitableVehicles", 
    "hasVehicleRankedBonus", 
    "isAccountMastered", 
    "isEnabled", 
    "isRankedPrbActive", 
    "isRankedShopEnabled", 
    "isSeasonRewarding", 
    "isSuitableVehicle", 
    "isUnset", 
    "isYearGap", 
    "isYearLBEnabled", 
    "isYearRewardEnabled", 
    "onEntitlementEvent", 
    "onGameModeStatusTick", 
    "onGameModeStatusUpdated", 
    "onKillWebOverlays", 
    "onSelectableRewardsChanged", 
    "onUpdated", 
    "onYearPointsChanges", 
    "runQuests", 
    "setRankedWelcomeCallback", 
    "showRankedAwardWindow", 
    "showRankedBattlePage", 
    "suitableVehicleIsAvailable", 
    "updateClientValues", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.awardWindowShouldBeShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankChangeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.clearRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.clearWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.doActionOnEntryPointClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getAwardTypeByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getBonusBattlesMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientBonusBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientEfficiency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientEfficiencyDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientSeasonInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientSeasonInfoUpdateTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientShields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getCompletedYearQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getCurrentDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getCurrentPointToCrystalRate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getCurrentRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getDivision

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getDivisions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getEntitlementEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getExpectedSeasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getLeagueRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getMaxPossibleRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getMaxRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getQualificationQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getQuestsForRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRankChangeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, changeInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRankDisplayInfoForBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRanksChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftRequiredBorder, rightRequiredBorder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRanksChainExt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentProgress, lastProgress, maxProgress, shields, lastShields, isBonusBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRanksChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRanksTops

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getSoundManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

**Additional Topics:** Sound and Audio

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getStatsComposer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getSuitableVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getTotalQualificationBattles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getWebOpenPageCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getWebSeasonProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getYearAwardsPointsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getYearLBSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getYearLBState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getYearRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getYearRewardPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getYearRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.hasPrimeTimesNextDayLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.hasPrimeTimesTotalLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.hasSpecialSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.hasVehicleRankedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isAccountMastered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isRankedPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isRankedShopEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isSeasonRewarding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isUnset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isYearGap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isYearLBEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isYearRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.runQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quests)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.setRankedWelcomeCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.showRankedAwardWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rankedInfo, questsProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.showRankedBattlePage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.suitableVehicleIsAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.updateClientValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.LabelState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACTIVE", 
    "ALL_DONE", 
    "EMPTY", 
    "INACTIVE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2537, 
  "attribute_names": [
    "ACCOUNTINFO_CREDITS", 
    "ACCOUNTINFO_CRYSTAL", 
    "ACCOUNTINFO_EVENTCOIN", 
    "ACCOUNTINFO_EXPERIENCE", 
    "ACCOUNTINFO_GOLD", 
    "ACCOUNTTYPES_BASE", 
    "ACCOUNTTYPES_DEMO", 
    "ACCOUNTTYPES_FREE", 
    "ACCOUNTTYPES_GUEST", 
    "ACCOUNTTYPES_PREMIUM", 
    "ACCOUNTTYPES_PREMIUMPLUS", 
    "ACCOUNTTYPES_PREMIUMPLUSSHORT", 
    "ACCOUNTTYPES_PREMIUMSHORT", 
    "ACCOUNTTYPES_SUBSCRIPTION", 
    "ACCOUNT_PROFILE_EMPTYBATTLELIST", 
    "AMMORELOAD_ADDITIONBUY", 
    "AMMORELOAD_AMMUNITION", 
    "AMMORELOAD_AUTOFILL", 
    "AMMORELOAD_CANCEL", 
    "AMMORELOAD_CLEARAMMUNITION", 
    "AMMORELOAD_DAMAGE_TITLE", 
    "AMMORELOAD_DAMAGE_UNITS", 
    "AMMORELOAD_FILL", 
    "AMMORELOAD_INTANK", 
    "AMMORELOAD_ONINVENTORY", 
    "AMMORELOAD_PIERCINGPOWER_TITLE", 
    "AMMORELOAD_PIERCINGPOWER_UNITS", 
    "AMMORELOAD_RELOADTITLE", 
    "AMMORELOAD_TITLE", 
    "AMMORELOAD_TOTALCOST", 
    "AWARDWINDOW_BOOSTERAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_BOOSTERAWARD_ADDITIONAL", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TILLTIME", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_DEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_DESCRIPTION_TIMEVALUE_UNDEFINED", 
    "AWARDWINDOW_BOOSTERAWARD_HEADER", 
    "AWARDWINDOW_CLOSEBUTTON", 
    "AWARDWINDOW_MISSION_ADDITIONALCOMPLETE", 
    "AWARDWINDOW_MISSION_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_MISSION_AVAILABLE", 
    "AWARDWINDOW_MISSION_COMPLETE", 
    "AWARDWINDOW_MISSION_CONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_MAINCONDITIONCOMPLETE", 
    "AWARDWINDOW_MISSION_NEXTBUTTON", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_MISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_OKBUTTON", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ACTIVATEBTN_LABEL", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_ADDITIONAL_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_AWARD_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_EXPERIENCE_RENT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_SLOT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_DESCRIPTION_TRAINING", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_HEADER", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_REWARDTEXT", 
    "AWARDWINDOW_PERSONALDISCOUNTAWARD_TITLE", 
    "AWARDWINDOW_PERSONALMISSION_ALREADYCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_AVAILABLE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETE", 
    "AWARDWINDOW_PERSONALMISSION_COMPLETEWITHHONORS", 
    "AWARDWINDOW_PERSONALMISSION_MAINCONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTONAWARD_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_BODY", 
    "AWARDWINDOW_PERSONALMISSION_NEXTBUTTON_TOOLTIP_HEADER", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONCOMPLETED", 
    "AWARDWINDOW_PERSONALMISSION_SIDECONDITIONNOTCOMPLETED", 
    "AWARDWINDOW_QUESTS_MEDALS_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONAL", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_ADDITIONALNOTCOMPLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDFORCOMLETE", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_AWARDRECIEVED", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_HEADER", 
    "AWARDWINDOW_QUESTS_TASKCOMPLETE_NEXTTASKAUTOCHOICE", 
    "AWARDWINDOW_QUESTS_VEHICLE_DESCRIPTION", 
    "AWARDWINDOW_QUESTS_VEHICLE_HEADER", 
    "AWARDWINDOW_RECRUITBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_DESCRIPTION", 
    "AWARDWINDOW_RECRUITERAWARD_HEADER", 
    "AWARDWINDOW_RECRUITERAWARD_OKBUTTON", 
    "AWARDWINDOW_RECRUITERAWARD_TITLE", 
    "AWARDWINDOW_TAKENEXTBUTTON", 
    "AWARDWINDOW_TELECOMAWARD_BUTTON_LABEL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_FULL_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_PREM_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHBROTHERHOOD_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_DESCRIPTION_WITHOUTCREW_TWITCHPRIME", 
    "AWARDWINDOW_TELECOMAWARD_HEADER_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_SUBDESCRIPTION_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_TITLE_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_DEFAULT", 
    "AWARDWINDOW_TELECOMAWARD_VEHICLES_TWITCHPRIME", 
    "AWARDWINDOW_TITLE_BOOSTERAWARD", 
    "AWARDWINDOW_TITLE_CREDITS", 
    "AWARDWINDOW_TITLE_NEWMEDALS", 
    "AWARDWINDOW_TITLE_NEWTANKMAN", 
    "AWARDWINDOW_TITLE_NEWVEHICLE", 
    "AWARDWINDOW_TITLE_TASKCOMPLETE", 
    "AWARDWINDOW_TITLE_TOKENS", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOROFEVERYTHING_TITLE", 
    "AWARDWINDOW_VEHICLECOLLECTOR_DESCRIPTION", 
    "AWARDWINDOW_VEHICLECOLLECTOR_HEADER", 
    "AWARDWINDOW_VEHICLECOLLECTOR_OKBUTTON", 
    "AWARDWINDOW_VEHICLECOLLECTOR_TITLE", 
    "BADGEPAGE_TUTORIAL_NEWSUFFIXBADGE", 
    "BADGE_CONFIRM", 
    "BADGE_NEW", 
    "BARRACKS_BTNDISSMISS", 
    "BARRACKS_BTNUNLOAD", 
    "BARRACKS_NOTRECRUITEDACTIVATEBEFORE", 
    "BATTLEABILITY_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCANCEL", 
    "BLUEPRINTS_CONVERSIONVIEW_BTNCONVERT", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_DESCRIPTION", 
    "BLUEPRINTS_CONVERSIONVIEW_MULTICONVERSION_TITLE", 
    "BLUEPRINTS_CONVERSIONVIEW_TITLE", 
    "BONUSTYPE_0", 
    "BONUSTYPE_1", 
    "BONUSTYPE_10", 
    "BONUSTYPE_11", 
    "BONUSTYPE_12", 
    "BONUSTYPE_13", 
    "BONUSTYPE_16", 
    "BONUSTYPE_18", 
    "BONUSTYPE_19", 
    "BONUSTYPE_2", 
    "BONUSTYPE_20", 
    "BONUSTYPE_21", 
    "BONUSTYPE_22", 
    "BONUSTYPE_24", 
    "BONUSTYPE_27", 
    "BONUSTYPE_29", 
    "BONUSTYPE_37", 
    "BONUSTYPE_38", 
    "BONUSTYPE_4", 
    "BONUSTYPE_42", 
    "BONUSTYPE_43", 
    "BONUSTYPE_44", 
    "BONUSTYPE_49", 
    "BONUSTYPE_5", 
    "BONUSTYPE_6", 
    "BONUSTYPE_7", 
    "BONUSTYPE_8", 
    "BONUSTYPE_9", 
    "BOOSTERBUYWINDOW_BUYBUTTONLABEL", 
    "BOOSTERBUYWINDOW_CANCELBUTTONLABEL", 
    "BOOSTERBUYWINDOW_PRICEPERITEM", 
    "BOOSTERBUYWINDOW_REARMCHECKBOXLABEL", 
    "BOOSTERBUYWINDOW_TITLE", 
    "BOOSTERINFO_CLOSEBTN", 
    "BOOSTERSELECTPOPOVER_REARMCHECKBOXLABEL", 
    "BOOSTERSELLWINDOW_PRICEPERITEM", 
    "BOOSTERSELLWINDOW_TITLE", 
    "BOOSTERSWINDOW_ACTIVEBOOSTERS", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_ACTIVATEBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_BUYBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_GOTOQUESTBTNLABEL", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_QUESTFOROPEN", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_TIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLERENDERER_UNDEFINETIME", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_EMPTY_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_MESSAGE", 
    "BOOSTERSWINDOW_BOOSTERSTABLE_NOINFO_NOTFOUND_TITLE", 
    "BOOSTERSWINDOW_CLOSEBTN_LABEL", 
    "BOOSTERSWINDOW_LEVELFILTERS_LABEL", 
    "BOOSTERSWINDOW_RETURNBTN_LABEL", 
    "BOOSTERSWINDOW_TABS_AVAILABLELABEL", 
    "BOOSTERSWINDOW_TABS_BUYLABEL", 
    "BOOSTERSWINDOW_TABS_NOTAVAILABLELABEL", 
    "BOOSTERSWINDOW_TITLE", 
    "BOOSTERSWINDOW_TYPEFILTERS_LABEL", 
    "BOOSTERS_COMMON_EFFECT_TIME", 
    "BOOSTERS_COMMON_EFFECT_VALUE", 
    "BOOSTERS_COMMON_NAME", 
    "BOOSTERS_TIMELEFT", 
    "BOOSTERS_TIMELEFT_DAYS", 
    "BOOSTERS_TIMELEFT_HOURS", 
    "BOOSTERS_TIMELEFT_LESSMIN", 
    "BOOSTERS_TIMELEFT_MIN", 
    "BOOSTER_BONUS_BOOSTER_CREDITS", 
    "BOOSTER_BONUS_BOOSTER_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_FL_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP", 
    "BOOSTER_BONUS_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_BONUS_BOOSTER_XP", 
    "BOOSTER_BONUS_ENUM", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_BONUSVALUETIME_ENUM", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREDITS", 
    "BOOSTER_DESCRIPTION_BOOSTER_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FL_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_DESCRIPTION_BOOSTER_REPAIR", 
    "BOOSTER_DESCRIPTION_BOOSTER_XP", 
    "BOOSTER_DESCRIPTION_EFFECTTIME", 
    "BOOSTER_DESCRIPTION_EFFECTVALUETIME", 
    "BOOSTER_DESCRIPTION_ENUM", 
    "BOOSTER_INFLUENCE_BOOSTER_CREDITS", 
    "BOOSTER_INFLUENCE_BOOSTER_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FL_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_INFLUENCE_BOOSTER_XP", 
    "BOOSTER_INFLUENCE_ENUM", 
    "BOOSTER_LABEL_BOOSTER_CREDITS", 
    "BOOSTER_LABEL_BOOSTER_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP", 
    "BOOSTER_LABEL_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_LABEL_BOOSTER_XP", 
    "BOOSTER_LIMIT_BOOSTER_FL_XP", 
    "BOOSTER_LIMIT_ENUM", 
    "BOOSTER_QUALITY_BIG", 
    "BOOSTER_QUALITY_ENUM", 
    "BOOSTER_QUALITY_MEDIUM", 
    "BOOSTER_QUALITY_SMALL", 
    "BOOSTER_USERNAME_BOOSTER_CREDITS", 
    "BOOSTER_USERNAME_BOOSTER_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_FL_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP", 
    "BOOSTER_USERNAME_BOOSTER_FREE_XP_AND_CREW_XP", 
    "BOOSTER_USERNAME_BOOSTER_REPAIR", 
    "BOOSTER_USERNAME_BOOSTER_XP", 
    "BOOSTER_USERNAME_ENUM", 
    "BROWSER_CUSTOMTITLE_ENUM", 
    "BROWSER_CUSTOMTITLE_FORT_CONGRATULATION", 
    "BROWSER_CUSTOMTITLE_FORT_OFFENSIVERESULT", 
    "BROWSER_DATAUNAVAILABLE_DESCRIPTION", 
    "BROWSER_DATAUNAVAILABLE_HEADER", 
    "BROWSER_WINDOW_TITLE", 
    "CAROUSELFILTER_IGR", 
    "CAROUSEL_TANK_FILTER_ALL", 
    "CAROUSEL_TANK_FILTER_ASSAULT", 
    "CAROUSEL_TANK_FILTER_AT_SPG", 
    "CAROUSEL_TANK_FILTER_BREAK", 
    "CAROUSEL_TANK_FILTER_CANINSTALLATTACHMENTS", 
    "CAROUSEL_TANK_FILTER_HEAVYTANK", 
    "CAROUSEL_TANK_FILTER_LIGHTTANK", 
    "CAROUSEL_TANK_FILTER_MEDIUMTANK", 
    "CAROUSEL_TANK_FILTER_OWN3DSTYLE", 
    "CAROUSEL_TANK_FILTER_READY", 
    "CAROUSEL_TANK_FILTER_SCOUT", 
    "CAROUSEL_TANK_FILTER_SNIPER", 
    "CAROUSEL_TANK_FILTER_SPG", 
    "CAROUSEL_TANK_FILTER_SUPPORT", 
    "CAROUSEL_TANK_FILTER_UNIVERSAL", 
    "CENTERISAVAILABLE", 
    "CENTERISUNAVAILABLE", 
    "CLASSES_ANYTYPE", 
    "CLASSES_AT_SPG", 
    "CLASSES_HEAVYTANK", 
    "CLASSES_LIGHTTANK", 
    "CLASSES_MEDIUMTANK", 
    "CLASSES_SHORT_ALLIANCE_FRANCE", 
    "CLASSES_SHORT_ALLIANCE_GERMANY", 
    "CLASSES_SHORT_ALLIANCE_USA", 
    "CLASSES_SHORT_ALLIANCE_USSR", 
    "CLASSES_SHORT_AT_SPG", 
    "CLASSES_SHORT_ENUM", 
    "CLASSES_SHORT_HEAVYTANK", 
    "CLASSES_SHORT_LIGHTTANK", 
    "CLASSES_SHORT_MEDIUMTANK", 
    "CLASSES_SHORT_SPG", 
    "CLASSES_SPG", 
    "COMMON_PREMIUMBUY", 
    "COMMON_PREMIUMCONTINUE", 
    "CONTEXTMENU_ACCEPTINVITATIONTOSQUAD", 
    "CONTEXTMENU_ADDTOFRIENDS", 
    "CONTEXTMENU_ADDTOIGNORED", 
    "CONTEXTMENU_APPEAL", 
    "CONTEXTMENU_ASSIGNOFFICER", 
    "CONTEXTMENU_ASSIGNPRIVATE", 
    "CONTEXTMENU_BOT", 
    "CONTEXTMENU_BOTNOACTIONS", 
    "CONTEXTMENU_BUY", 
    "CONTEXTMENU_BUYANDEQUIP", 
    "CONTEXTMENU_BUYORTRADEIN", 
    "CONTEXTMENU_CANCELBUY", 
    "CONTEXTMENU_CLANINFO", 
    "CONTEXTMENU_COMMENDBACK", 
    "CONTEXTMENU_COMMENDFIRST", 
    "CONTEXTMENU_COMPARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterBonusLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterDescriptionBVTLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterDescriptionLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterInfluenceLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterLimitLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterQualityLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterTypeLocale

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.browser_customtitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.classesShort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.contextmenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.cst_item_ctx_menu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.datetime_months

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.datetime_months_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.datetime_months_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.datetime_weekdays_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.datetime_weekdays_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.denunciation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.getNationTreeTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.hangarHeaderBattleQuestsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.hangarHeaderMapboxProgressionLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.hangarHeaderPersonalMissionsLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.header_level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.header_vehicletype

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.header_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.internetProviderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.internetProviderTariff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.levels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.levels_roman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.loading_battletypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.loading_battletypes_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.moduleinfo_compatible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.nations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.tank_params

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.tankcarousel_vehiclestates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.tankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_MarathonQuestsFlag__marathonsCtrl", 
    "_QUEST_TYPE", 
    "formatQuests", 
    "isFlagSuitable", 
    "showQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag.formatQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag.isFlagSuitable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag.showQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questType, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RANKED_DAILY_GROUP_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ranked_daily

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS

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

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ServicesLocator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "appLoader", 
    "battleResults", 
    "boosterStateProvider", 
    "clear", 
    "connectionMgr", 
    "eventsCache", 
    "eventsController", 
    "gameState", 
    "gameplay", 
    "goodiesCache", 
    "hangarSpace", 
    "itemsCache", 
    "lobbyContext", 
    "loginManager", 
    "offersProvider", 
    "onDisconnected", 
    "rareAchievesCache", 
    "settingsCache", 
    "settingsCore", 
    "soundCtrl", 
    "statsCollector", 
    "uiLoggingCore", 
    "webCtrl"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ServicesLocator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ServicesLocator"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ServicesLocator.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ServicesLocator"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS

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

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS"
}

**Additional Topics:** Hangar and Garage

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 419, 
  "attribute_names": [
    "ACCOUNT_COMPLETION", 
    "ACCOUNT_COMPLETION_SET", 
    "ACHIEVEMENT", 
    "ACHIEVEMENTS_SET", 
    "ACHIEVEMENT_ATTR", 
    "ACHIEVEMENT_UI", 
    "ACTION_PRICE", 
    "ACTION_SLOT_PRICE", 
    "ADDITIONAL_AWARDS", 
    "ADDITIONAL_REWARDS", 
    "ADVENT_CALENDAR_CUSTOMIZATION_ITEM", 
    "ADVENT_CALENDAR_SET", 
    "ADVENT_CALENDAR_TANKMAN_NOT_RECRUITED", 
    "AMMUNITION_EMPTY_SLOT", 
    "ARMOR_INSPECTOR_SHELL", 
    "AWARD_BATTLE_BOOSTER", 
    "AWARD_DEMOUNT_KIT", 
    "AWARD_MODULE", 
    "AWARD_SHELL", 
    "AWARD_VEHICLE", 
    "BADGE", 
    "BADGES_SET", 
    "BADGES_SUFFIX_ITEM", 
    "BADGES_SUFFIX_ITEM_UI", 
    "BADGES_SUFFIX_RANKED_ITEM", 
    "BADGES_SUFFIX_RANKED_ITEM_UI", 
    "BADGE_LOYAL_SERVICE", 
    "BASE_VEHICLE_PARAMETERS", 
    "BATTLE_BLOCK_TOOLTIPS", 
    "BATTLE_BOOSTER_BLOCK", 
    "BATTLE_BOOSTER_COMPARE", 
    "BATTLE_CONSUMABLE", 
    "BATTLE_OPT_DEVICE", 
    "BATTLE_OPT_DEVICE_UI", 
    "BATTLE_PASS_GIFT_TOKEN", 
    "BATTLE_PASS_GIFT_TOKEN_UI", 
    "BATTLE_PASS_POINTS", 
    "BATTLE_PASS_SET", 
    "BATTLE_PASS_VEHICLE_POINTS", 
    "BATTLE_ROYALE_BATTLE_PROGRESSION", 
    "BATTLE_ROYALE_COMPLETED_QUESTS_INFO", 
    "BATTLE_ROYALE_MODULES", 
    "BATTLE_ROYALE_MODULES_HANGAR", 
    "BATTLE_ROYALE_SELECTOR_CALENDAR_INFO", 
    "BATTLE_ROYALE_TANKMAN", 
    "BATTLE_STATS_ACHIEVS", 
    "BATTLE_STATS_MARKS_ON_GUN_ACHIEVEMENT", 
    "BLOCKS_DEFAULT_UI", 
    "BLUEPRINTS_SET", 
    "BLUEPRINT_CONVERT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_INFO", 
    "BLUEPRINT_EMPTY_SLOT_UI", 
    "BLUEPRINT_FRAGMENT_INFO", 
    "BLUEPRINT_FRAGMENT_UI", 
    "BLUEPRINT_INFO", 
    "BLUEPRINT_RANDOM_INFO", 
    "BLUEPRINT_RANDOM_NATIONAL_INFO", 
    "BLUEPRINT_UI", 
    "BOOSTER", 
    "BOOSTERS_BOOSTER_INFO", 
    "BOOSTERS_BOOSTER_INFO_UI", 
    "BOOSTERS_QUESTS", 
    "BOOSTERS_SET", 
    "BPCOIN_INFO", 
    "BRCOIN_INFO_FULL_SCREEN", 
    "CAROUSEL_VEHICLE", 
    "CLAN_COMMON_INFO", 
    "CLAN_COMMON_INFO_UI", 
    "CLAN_INFO", 
    "CLAN_INFO_UI", 
    "CLAN_PROFILE_FORT_BUILDING", 
    "CLAN_PROFILE_FORT_BUILDING_UI", 
    "CLAN_PROFILE_REQUEST_ACCPETED", 
    "CLAN_PROFILE_REQUEST_DECLINED", 
    "CLAN_PROFILE_REQUEST_EXPIRED", 
    "CLAN_RESERVE_INFO", 
    "COLLECTION_ITEM", 
    "COLUMN_FIELDS_UI", 
    "COMMANDER_BONUS", 
    "COMMON_SET", 
    "COMPARE_MODULE", 
    "COMPARE_SHELL", 
    "COMPARE_SLOT_MODULE", 
    "COMPLEX", 
    "COMPLEX_UI", 
    "CONTACT", 
    "CONTACT_UI", 
    "CONTEXT_VEHICLE_MODULE", 
    "CREDITS_INFO", 
    "CREDITS_INFO_FULL_SCREEN", 
    "CREDITS_INFO_SIMPLE", 
    "CREDITS_STATS", 
    "CREDITS_STATS_FULL_SCREEN", 
    "CREW_BOOK", 
    "CREW_BOOK_SET", 
    "CREW_BUNDLE_SET", 
    "CREW_PERK_ALT_GF", 
    "CREW_PERK_GF", 
    "CREW_SKILL_UNTRAINED", 
    "CREW_SKIN", 
    "CREW_SKIN_SET", 
    "CRYSTAL_INFO", 
    "CRYSTAL_INFO_FULL_SCREEN", 
    "CRYSTAL_INFO_SIMPLE", 
    "CUSTOMIZATION_ITEM_UI", 
    "CUSTOMIZATION_SET", 
    "CYBER_SPORT_SELECTED_VEHICLE", 
    "CYBER_SPORT_SET", 
    "CYBER_SPORT_SLOT", 
    "CYBER_SPORT_SLOT_SELECTED", 
    "CYBER_SPORT_TEAM", 
    "CYBER_SPORT_UNIT_LEVEL", 
    "CYBER_SPORT_VEHICLE_NOT_READY", 
    "DEFAULT", 
    "DEFAULT_BATTLE_BOOSTER", 
    "DEFAULT_CREW_MEMBER", 
    "DEFAULT_MODULE", 
    "DEFAULT_SHELL", 
    "DEMOUNT_KIT_SET", 
    "DEVELOPMENT_SET", 
    "DIRECT_MODULE", 
    "DOG_TAGS_INFO", 
    "DOG_TAGS_INFO_UI", 
    "EASY_TANK_EQUIP_VEHICLE_ADVANCED_PARAMETERS", 
    "EFFICIENCY_PARAM", 
    "ELEN_SET", 
    "EMPTY_SKILL_GF", 
    "ENVIRONMENT", 
    "ENVIRONMENT_UI", 
    "EPIC_AWARD_BATTLE_BOOSTER", 
    "EPIC_BATTLE_CALENDAR_INFO", 
    "EPIC_BATTLE_COMPLETED_QUESTS_INFO", 
    "EPIC_BATTLE_INSTRUCTION_TOOLTIP", 
    "EPIC_BATTLE_RECERTIFICATION_FORM_TOOLTIP", 
    "EPIC_BATTLE_SELECTOR_INFO", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "EPIC_QUESTS_PREVIEW", 
    "EPIC_RANK_UNLOCK_INFO", 
    "EPIC_SKILL_INFO", 
    "EPIC_SKILL_SLOT_INFO", 
    "EPIC_SKILL_SLOT_SETUP_INFO", 
    "EQUIPMENT_UI", 
    "EQUIP_COIN_INFO", 
    "EQUIP_COIN_INFO_FULL_SCREEN", 
    "EVENT_BOARDS_BADGE", 
    "EVENT_BOARDS_BADGES_GROUP", 
    "EVENT_COIN_INFO", 
    "EVENT_QUESTS_PREVIEW", 
    "EXCHANGE_RATE_DISCOUNT_INFO", 
    "EXCHANGE_RATE_LIMITED_DISCOUNT_INFO", 
    "EXTENDED_AWARD_VEHICLE", 
    "FINAL_STSTS_UI", 
    "FORT_CONSUMABLE_ORDER", 
    "FORT_DIVISION", 
    "FORT_DIVISION_UI", 
    "FORT_POPOVER_DEFRESPROGRESS", 
    "FORT_POPOVER_DEFRESPROGRESS_UI", 
    "FORT_SORTIE", 
    "FORT_SORTIE_SERVER_LIMIT", 
    "FORT_SORTIE_SERVER_LIMIT_UI", 
    "FORT_SORTIE_SET", 
    "FORT_SORTIE_SLOT", 
    "FORT_SORTIE_TIME_LIMIT", 
    "FORT_SORTIE_TIME_LIMIT_UI", 
    "FORT_SORTIE_UI", 
    "FORT_WRONG_TIME", 
    "FREEXP_INFO", 
    "FREEXP_INFO_FULL_SCREEN", 
    "FREEXP_INFO_SIMPLE", 
    "FREE_SHEET", 
    "FREE_SHEET_NOT_ENOUGH", 
    "FREE_SHEET_RETURN", 
    "FREE_SHEET_USED", 
    "FRONTLINE_BATTLE_ABILITY", 
    "FRONTLINE_BATTLE_SET", 
    "FRONTLINE_COUPON", 
    "FRONTLINE_LOBBY_SET", 
    "FRONTLINE_PRICE_DISCOUNT", 
    "FRONTLINE_RANDOM_RESERVE", 
    "FRONTLINE_RANK", 
    "GF_TEST_TOOLTIP", 
    "GLOBAL_RATING", 
    "GOLD_ALTERNATIVE_INFO", 
    "GOLD_ALTERNATIVE_STATS", 
    "GOLD_INFO", 
    "GOLD_INFO_FULL_SCREEN", 
    "GOLD_INFO_SIMPLE", 
    "GOLD_STATS", 
    "GOLD_STATS_FULL_SCREEN", 
    "HANGAR_CARD_MODULE", 
    "HANGAR_CAROUSEL_VEHICLE", 
    "HANGAR_MODULE", 
    "HANGAR_SHELL", 
    "HANGAR_SLOT_MODULE", 
    "HANGAR_SLOT_SPEC", 
    "HANGAR_TUTORIAL_AMMUNITION", 
    "HANGAR_TUTORIAL_AMMUNITION_UI", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES", 
    "HANGAR_TUTORIAL_CUSTOMIZATION_TYPES_UI", 
    "HANGAR_TUTORIAL_EQUPMENT", 
    "HANGAR_TUTORIAL_EQUPMENT_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_ADDITIONAL_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_FREE_SKILLS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_PERKS_UI", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS", 
    "HANGAR_TUTORIAL_PERSONAL_CASE_SKILLS_UI", 
    "HEADER_BUTTON_INFO", 
    "HISTORICAL_VEHICLE", 
    "IGR_INFO", 
    "IGR_INFO_UI", 
    "INBLOCKS_DEFAULT_UI", 
    "INVENTORY_BATTLE_BOOSTER", 
    "INVENTORY_MODULE", 
    "INVENTORY_SHELL", 
    "INVENTORY_VEHICLE", 
    "LADDER", 
    "LADDER_REGULATIONS", 
    "LADDER_REGULATIONS_UI", 
    "LADDER_UI", 
    "MAP", 
    "MAPBOX_CALENDAR", 
    "MAPBOX_CALENDAR_DAY", 
    "MAPBOX_LOBBY_SET", 
    "MAPBOX_PROGRESSION_PREVIEW", 
    "MAPBOX_SELECTOR_INFO", 
    "MAP_SMALL", 
    "MAP_SMALL_UI", 
    "MAP_UI", 
    "MARATHON_QUESTS_PREVIEW", 
    "MARATHON_SET", 
    "MARKS_ON_GUN_ACHIEVEMENT", 
    "MARKS_ON_GUN_UI", 
    "MARK_OF_MASTERY", 
    "MARK_OF_MASTERY_UI", 
    "MENTOR_ASSIGNMENT", 
    "MENTOR_LICENSE", 
    "MISSIONS_TOKEN", 
    "MISSIONS_TOKEN_UI", 
    "MISSION_VEHICLE", 
    "MISSION_VEHICLE_TYPE", 
    "NATION_CHANGE_BATTLE_BOOSTER", 
    "NATION_CHANGE_HANGAR_MODULE", 
    "NATION_CHANGE_HANGAR_SHELL", 
    "NOT_ENOUGH_MONEY", 
    "OLD_RESERVE_MODULE", 
    "OPERATION", 
    "OPERATIONS_CHAIN_DETAILS", 
    "OPERATION_POSTPONED", 
    "OPTDEV_SLOT_STATE_ACTIVE_SELECTED", 
    "OPTDEV_SLOT_STATE_EMPTY", 
    "OPTDEV_SLOT_STATE_EMPTY_SELECTED", 
    "OPT_DEVICE_EMPTY_SLOT", 
    "PACK_RENT_VEHICLES", 
    "PERSONAL_MISSIONS_MAP_REGION", 
    "PERSONAL_MISSIONS_POINTS", 
    "PERSONAL_MISSIONS_TANKMODULE", 
    "PERSONAL_MISSIONS_TANKWOMAN", 
    "PERSONAL_MISSION_INFO", 
    "PERSONAL_MISSION_OPERATION_DISABLED", 
    "PERSONAL_MISSION_SET", 
    "PERSONAL_QUESTS_PREVIEW", 
    "PERSONAL_RESERVES_WIDGET", 
    "PREVIEW_MODULE", 
    "PRICE_DISCOUNT", 
    "PRIVATE_QUESTS_CHAIN", 
    "PRIVATE_QUESTS_FALLOUT_TILE", 
    "PRIVATE_QUESTS_FEMALE_TANKMAN_AWARD", 
    "PRIVATE_QUESTS_TILE", 
    "PRIVATE_QUESTS_TOKENS_AWARD", 
    "PRIVATE_QUESTS_UI", 
    "QUESTS_PREVIEW", 
    "QUESTS_SET", 
    "QUESTS_VEHICLE_BONUSES", 
    "RANKED_BATTLES_BONUS", 
    "RANKED_BATTLES_EFFICIENCY", 
    "RANKED_BATTLES_LEAGUE", 
    "RANKED_BATTLES_POSITION", 
    "RANKED_BATTLES_RANK", 
    "RANKED_BATTLES_SELECTABLE_REWARD", 
    "RANKED_BATTLES_YEAR_REWARD", 
    "RANKED_CALENDAR_DAY_INFO", 
    "RANKED_CALENDAR_DAY_INFO_EXTENDED", 
    "RANKED_DIVISION_INFO", 
    "RANKED_QUESTS_PREVIEW", 
    "RANKED_SELECTOR_INFO", 
    "RANKED_SET", 
    "RANKED_STEP", 
    "RANKED_UNAVAILABLE_INFO", 
    "REFERRAL_AWARDS", 
    "REFERRAL_BADGE", 
    "REFERRAL_PROGRAM_SET", 
    "REF_SYS_DIRECTS_UI", 
    "REF_SYS_RESERVES_UI", 
    "RESEARCH_BUTTON", 
    "RESERVE_MODULE", 
    "ROYALE_BATTLE_SET", 
    "ROYALE_LOBBY_SET"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags._logger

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

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.getActiveQuestLabel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (total, completed)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.makeString

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.setHideDoneFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.showMissionsCategories

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (missionID=, groupID=, anchor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.showMissionsElen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventQuestsID=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.showMissionsMarathon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (marathonPrefix=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.TOOLTIPS_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.showSurvey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMapboxController.surveyManager (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.isAnyQuestAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.getFirstAvailableQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.getAllAvailableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.getQuestForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.getCurrentModeQuestsForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.isNewbiePlayer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.getQuestGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsController.getInventoryVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ServicesLocator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ServicesLocator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ServicesLocator.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ServicesLocator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ServicesLocator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientShields (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getExpectedSeasons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientEfficiencyDiff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientEfficiency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getEntitlementEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.updateClientValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isSeasonRewarding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getAwardTypeByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.awardWindowShouldBeShown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getStatsComposer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getCurrentRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.hasPrimeTimesTotalLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getCompletedYearQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRankDisplayInfoForBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getSuitableVehicleLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getTotalQualificationBattles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getBonusBattlesMultiplier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRankChangeStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isAccountMastered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isYearGap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.vehicleIsAvailableForRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getDivisions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isYearRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getYearLBSize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getWebSeasonProvider (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRanksChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.vehicleIsAvailableForBuy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isYearLBEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isRankedPrbActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.hasPrimeTimesNextDayLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getSoundManager (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getLeagueRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getMaxRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isRankedShopEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.clearRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRanksChain (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getYearAwardsPointsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getCurrentDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRanksTops (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.runQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getCurrentPointToCrystalRate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.hasVehicleRankedBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getRanksChainExt (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getQuestsForRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.doActionOnEntryPointClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isUnset (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getAlertBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.showRankedAwardWindow (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientSeasonInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.suitableVehicleIsAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getYearLBState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getYearRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getMaxPossibleRank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientSeasonInfoUpdateTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getYearRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getDailyBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.hasSpecialSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getClientBonusBattlesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getYearRewardPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.isSuitableVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.hasSuitableVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.showRankedBattlePage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getDivision (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.getQualificationQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.clearWebOpenPageCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IRankedBattlesController.setRankedWelcomeCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.version (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ElenQuestsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ElenQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ElenQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ElenQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.ElenQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.base_flags.IQuestsFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag.isFlagSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.HANGAR_HEADER_QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.initiateConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.isConnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.serverUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.setLastLogin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.connectionMethod (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.stopRetryConnection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.peripheryRoutingGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.serverUserNameShort (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.isDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.areaID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.loginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.disconnect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.isAvailablePeriphery (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.url (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.checkClientServerVersions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.lastLoginName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.availableHosts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.setKickedFromServer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.databaseID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.setPeripheryRoutingGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.peripheryID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IConnectionManager.isStandalone (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MarathonQuestsFlag.isFlagSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.LabelState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IQuestsFlag.isFlagSuitable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.cleanEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.hasEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getMyLeaderboardInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.joinEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getPlayerEventsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getMyEventsTopData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getLeaderboard (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.updateHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.leaveEvent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getHangarFlagData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getEventsSettingsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getPlayerProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getHangarFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.isElenQuestsStatusWrong (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IEventBoardController.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.cst_item_ctx_menu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterInfluenceLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterBonusLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.header_level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.browser_customtitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.nations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.tank_params (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.datetime_months_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.contextmenu (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.tankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.internetProviderTariff (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.denunciation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.datetime_months (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.loading_battletypes_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.hangarHeaderPersonalMissionsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterDescriptionLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.datetime_weekdays_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.classesShort (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterDescriptionBVTLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.loading_battletypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.getNationTreeTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.internetProviderName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterTypeLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.levels_roman (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.levels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.hangarHeaderMapboxProgressionLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.hangarHeaderBattleQuestsLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterLimitLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.datetime_months_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.tankcarousel_vehiclestates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.datetime_weekdays_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.moduleinfo_compatible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.header_vehicletype (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.header_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MENU.boosterQualityLocale (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag._getLabelAndFlagType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BattleQuestsFlag._getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MapboxQuestsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MapboxQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MapboxQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MapboxQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.MapboxQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RankedQuestsFlag - **INHERITS** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.BaseQuestFlag (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RankedQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RankedQuestsFlag.formatQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RankedQuestsFlag - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.RankedQuestsFlag.showQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.header_helpers.quest_flags.IMarathonEventsController.getQuestsData (Runtime class dictionary)