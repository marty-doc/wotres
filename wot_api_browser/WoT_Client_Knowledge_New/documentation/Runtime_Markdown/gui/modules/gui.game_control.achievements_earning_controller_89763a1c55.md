# gui.game_control.achievements_earning_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.game_control.achievements_earning_controller
- **Objects:** 223
- **Updated:** 2026-12-02 11:05:11

## Objects

### gui.game_control.achievements_earning_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/achievements_earning_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "Achievements20EarningController", 
    "BigWorld", 
    "Command", 
    "CommandBuilder", 
    "CommandQueueManager", 
    "EVENT_BUS_SCOPE", 
    "EarningAnimationCommand", 
    "IAchievements20EarningController", 
    "IAchievementsController", 
    "IGuiLoader", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ILobbyContext", 
    "IS_DEVELOPMENT", 
    "ISettingsCore", 
    "ISystemMessages", 
    "LOG_DEBUG_DEV", 
    "LUI_RULES", 
    "NotificationCommand", 
    "PrintCommand", 
    "R", 
    "RewardScreenCommand", 
    "SCH_CLIENT_MSG_TYPE", 
    "SFWindow", 
    "TimeStampUpdateCommand", 
    "VIEW_ALIAS", 
    "WindowImpl", 
    "WindowLayer", 
    "WindowStatus", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_playerEvents", 
    "getAchievementsEarnedBeforeTime", 
    "getBonusTuples", 
    "partial", 
    "replace_none_kwargs", 
    "showAdvancedAchievementsRewardView", 
    "typing"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_Achievements20EarningController__ACTIVE_WINDOW_STATUSES", 
    "_Achievements20EarningController__HIGH_PRIORITY_WINDOWS", 
    "_Achievements20EarningController__HIGH_PRIORITY_WULF_WINDOWS", 
    "_Achievements20EarningController__RESTRICTED_LAYERS", 
    "_Achievements20EarningController__achievementsEarned", 
    "_Achievements20EarningController__addControllerListeners", 
    "_Achievements20EarningController__addFlowListeners", 
    "_Achievements20EarningController__advAchmntCtrl", 
    "_Achievements20EarningController__clearQueue", 
    "_Achievements20EarningController__commandBuilder", 
    "_Achievements20EarningController__commandQueueManager", 
    "_Achievements20EarningController__diffToCommands", 
    "_Achievements20EarningController__getDossierDescr", 
    "_Achievements20EarningController__guiLoader", 
    "_Achievements20EarningController__isEarningLockedByLayer", 
    "_Achievements20EarningController__isEarningLockedByViews", 
    "_Achievements20EarningController__lobbyContext", 
    "_Achievements20EarningController__onAchievementsEarned", 
    "_Achievements20EarningController__onArenaCreated", 
    "_Achievements20EarningController__onWindowStatusChanged", 
    "_Achievements20EarningController__removeControllerListeners", 
    "_Achievements20EarningController__removeFlowListeners", 
    "_Achievements20EarningController__settingsCore", 
    "_Achievements20EarningController__stop", 
    "fini", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "pause", 
    "resume"
  ], 
  "bases": [
    "skeletons.gui.game_control.IAchievements20EarningController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__achievementsEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__addControllerListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__addFlowListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__clearQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__diffToCommands

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__getDossierDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__isEarningLockedByLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__isEarningLockedByViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__onAchievementsEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__onArenaCreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, newStatus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__removeControllerListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__removeFlowListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController.pause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Achievements20EarningController.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Achievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Command

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_Command__isReleased", 
    "_Command__receiver", 
    "execute", 
    "isReleased", 
    "release", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Command.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Command"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Command.isReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Command"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Command.release

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Command"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.Command.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.Command"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_CommandBuilder__advAchmntCtrl", 
    "_CommandBuilder__limitedUICtrl", 
    "_CommandBuilder__settingsCore", 
    "_createAchievementDataDebugCommand", 
    "_createDebugMessageCommand", 
    "_createEarningAnimationCommand", 
    "_createNotificationCommand", 
    "_createRewardScreenCommand", 
    "_createTimeStampUpdateCommand", 
    "_getMultipleText", 
    "_getNewAchievementIterator", 
    "_getTrophyText", 
    "_isMultiple", 
    "_isTrophy", 
    "createEarnAchievementChain"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandBuilder._createAchievementDataDebugCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, receiver, achievementData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandBuilder._createDebugMessageCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, receiver, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandBuilder._createEarningAnimationCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, receiver, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandBuilder._createNotificationCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, receiver, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.game_control.achievements_earning_controller.CommandBuilder._createRewardScreenCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, receiver, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

### gui.game_control.achievements_earning_controller.CommandBuilder._createTimeStampUpdateCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, receiver, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandBuilder._getMultipleText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isMultiple)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandBuilder._getNewAchievementIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandBuilder._getTrophyText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTrophy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandBuilder._isMultiple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandBuilder._isTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandBuilder.createEarnAchievementChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, receiver, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandBuilder"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandQueueManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CommandQueueManager__commandChains", 
    "_CommandQueueManager__commandQueue", 
    "_CommandQueueManager__currentCommand", 
    "_CommandQueueManager__isPaused", 
    "executeNextCommand", 
    "pause", 
    "pushChain", 
    "resume", 
    "saveCurrentChainTimestamp", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandQueueManager.executeNextCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandQueueManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandQueueManager.pause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandQueueManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandQueueManager.pushChain

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandQueueManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandQueueManager.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandQueueManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandQueueManager.saveCurrentChainTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandQueueManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Progression and Economy

### gui.game_control.achievements_earning_controller.CommandQueueManager.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.CommandQueueManager"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking, Progression and Economy

### gui.game_control.achievements_earning_controller.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.game_control.achievements_earning_controller.EarningAnimationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_EarningAnimationCommand__data", 
    "_EarningAnimationCommand__isMultiple", 
    "_EarningAnimationCommand__isTrophy", 
    "execute", 
    "stop"
  ], 
  "bases": [
    "gui.game_control.achievements_earning_controller.Command"
  ]
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.EarningAnimationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.EarningAnimationCommand"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.EarningAnimationCommand.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.EarningAnimationCommand"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievements20EarningController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "pause", 
    "resume"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievements20EarningController.pause

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievements20EarningController.resume

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievements20EarningController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "getAchievementByID", 
    "getCurrentScore", 
    "getMainAdvancedAchievementsPageVisited", 
    "getPrevAchievementsScore", 
    "getPrevCategoryData", 
    "getPrevPlayerCollectionProgress", 
    "getPrevTrophy", 
    "getProgress", 
    "getSeenTrophiesAdvancedAchievements", 
    "getShowHint", 
    "getTotalAchievementsCount", 
    "getTotalScore", 
    "getTotalUnseenAdvancedAchievementsCount", 
    "getTrophiesAchievements", 
    "getTrophiesAchievementsScore", 
    "getUnseenAdvancedAchievements", 
    "getUnseenAdvancedAchievementsCount", 
    "getUnseenTrophiesAdvancedAchievementsCount", 
    "initUnseenAdvancedAchievements", 
    "onNewAchievementsEarned", 
    "onUnseenAchievementsUpdate", 
    "onUpdate", 
    "seeUnseenAdvancedAchievement", 
    "seeUnseenTrophiesAdvancedAchievement", 
    "setMainAdvancedAchievementsPageVisited", 
    "setPrevAchievementsScore", 
    "setPrevCategoryData", 
    "setPrevPlayerCollectionProgress", 
    "setPrevTrophy", 
    "setShowHint"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getAchievementByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementID, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getCurrentScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getProgress

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getSeenTrophiesAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getTotalAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getTotalScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getTotalUnseenAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getTrophiesAchievements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getTrophiesAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getUnseenAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.initUnseenAdvancedAchievements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.seeUnseenAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.seeUnseenTrophiesAdvancedAchievement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, achievementCategory, achievementID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.setMainAdvancedAchievementsPageVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.setPrevAchievementsScore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.setPrevCategoryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.setPrevPlayerCollectionProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.setPrevTrophy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IAchievementsController.setShowHint

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IAchievementsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IGuiLoader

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

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.achievements_earning_controller.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Logging and Diagnostics

### gui.game_control.achievements_earning_controller.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.achievements_earning_controller.IItemsCache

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Vehicles

### gui.game_control.achievements_earning_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILimitedUIController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.achievements_earning_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.achievements_earning_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.achievements_earning_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Entities and Components, Equipment and Consumables

### gui.game_control.achievements_earning_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.achievements_earning_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.game_control.achievements_earning_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.achievements_earning_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Localization and Text

### gui.game_control.achievements_earning_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ILobbyContext"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.game_control.achievements_earning_controller.IS_DEVELOPMENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISettingsCore"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Resources and Configuration

### gui.game_control.achievements_earning_controller.ISystemMessages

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.game_control.achievements_earning_controller.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.game_control.achievements_earning_controller.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISystemMessages"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.game_control.achievements_earning_controller.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.ISystemMessages"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.game_control.achievements_earning_controller.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISystemMessages"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.game_control.achievements_earning_controller.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.ISystemMessages"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.game_control.achievements_earning_controller.LOG_DEBUG_DEV

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### gui.game_control.achievements_earning_controller.NotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_NotificationCommand__body", 
    "_NotificationCommand__header", 
    "_NotificationCommand__isMultiple", 
    "_NotificationCommand__isTrophy", 
    "_NotificationCommand__systemMessages", 
    "_NotificationCommand__targetData", 
    "execute"
  ], 
  "bases": [
    "gui.game_control.achievements_earning_controller.Command"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.game_control.achievements_earning_controller.NotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.NotificationCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Social Features and Communication

### gui.game_control.achievements_earning_controller.PrintCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_PrintCommand__message", 
    "execute"
  ], 
  "bases": [
    "gui.game_control.achievements_earning_controller.Command"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.PrintCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.PrintCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.R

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

**Additional Topics:** XML and Game Configuration, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.RewardScreenCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_RewardScreenCommand__bonusTuples", 
    "execute"
  ], 
  "bases": [
    "gui.game_control.achievements_earning_controller.Command"
  ]
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

### gui.game_control.achievements_earning_controller.RewardScreenCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.RewardScreenCommand"
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

### gui.game_control.achievements_earning_controller.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.SFWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_SFWindow__fireEvent", 
    "_SFWindow__guiLoader", 
    "_SFWindow__loadParams", 
    "_SFWindow__onViewDispose", 
    "_SFWindow__scope", 
    "_SFWindow__view", 
    "_finalize", 
    "args", 
    "content", 
    "getName", 
    "isParamsEqual", 
    "kwargs", 
    "load", 
    "loadParams", 
    "onContentLoaded", 
    "setContent", 
    "setViewLoaded", 
    "showingStatus", 
    "wait", 
    "windowStatus"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.SFWindow._SFWindow__onViewDispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

### gui.game_control.achievements_earning_controller.SFWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.SFWindow.content

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.SFWindow.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.SFWindow.isParamsEqual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.SFWindow.load

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.SFWindow.loadParams

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.SFWindow.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.SFWindow.setViewLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

### gui.game_control.achievements_earning_controller.SFWindow.showingStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.SFWindow.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.SFWindow.windowStatus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.SFWindow"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.game_control.achievements_earning_controller.TimeStampUpdateCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_TimeStampUpdateCommand__settingsCore", 
    "_TimeStampUpdateCommand__timestamp", 
    "execute", 
    "saveTimestamp"
  ], 
  "bases": [
    "gui.game_control.achievements_earning_controller.Command"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.TimeStampUpdateCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.TimeStampUpdateCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.TimeStampUpdateCommand.saveTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.TimeStampUpdateCommand"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Python API and Object Model

### gui.game_control.achievements_earning_controller.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy, Python API and Object Model

### gui.game_control.achievements_earning_controller.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.achievements_earning_controller.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.WindowStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.game_control.achievements_earning_controller.g_playerEvents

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Progression and Economy

### gui.game_control.achievements_earning_controller.getAchievementsEarnedBeforeTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dossierDescr, requestedTimestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.getBonusTuples

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.partial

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.replace_none_kwargs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Progression and Economy

### gui.game_control.achievements_earning_controller.showAdvancedAchievementsRewardView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusTuples, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Entities and Components, Equipment and Consumables

## Relationships

- gui.game_control.achievements_earning_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.EarningAnimationCommand - **INHERITS** -> gui.game_control.achievements_earning_controller.Command (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.EarningAnimationCommand - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.EarningAnimationCommand.stop (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.EarningAnimationCommand - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.EarningAnimationCommand.execute (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Command - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.Command - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Command.execute (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Command - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Command.release (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Command - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Command.isReleased (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Command - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Command.stop (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.achievements_earning_controller.TimeStampUpdateCommand - **INHERITS** -> gui.game_control.achievements_earning_controller.Command (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.TimeStampUpdateCommand - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.TimeStampUpdateCommand.saveTimestamp (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.TimeStampUpdateCommand - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.TimeStampUpdateCommand.execute (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.NotificationCommand - **INHERITS** -> gui.game_control.achievements_earning_controller.Command (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.NotificationCommand - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.NotificationCommand.execute (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ILimitedUIController.isInited (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ILimitedUIController.version (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ILimitedUIController - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.WindowImpl - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.WindowImpl._onClosed (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.WindowImpl._onMinimize (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.WindowImpl.center (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.WindowImpl.area (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.WindowImpl - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.WindowImpl.move (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.WindowImpl.cascade (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowImpl - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.WindowImpl.windowModel (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.WindowImpl - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.IGuiLoader.scale (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.IGuiLoader.formatters (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IGuiLoader.fini (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IGuiLoader - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IGuiLoader.init (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IGuiLoader - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.IGuiLoader.tutorial (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.CommandBuilder - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.CommandBuilder - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandBuilder._createNotificationCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandBuilder._getNewAchievementIterator (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandBuilder.createEarnAchievementChain (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandBuilder._createAchievementDataDebugCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandBuilder._getMultipleText (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandBuilder._getTrophyText (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandBuilder._isTrophy (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandBuilder._isMultiple (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandBuilder._createEarningAnimationCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandBuilder._createDebugMessageCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandBuilder._createRewardScreenCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandBuilder - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandBuilder._createTimeStampUpdateCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ISettingsCore.isReady (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.applySetting (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.fini (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.packSettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.clear (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.init (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.getSetting (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ISettingsCore.storages (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ISettingsCore.options (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.applySettings (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISettingsCore - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.IItemsCache.items (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IItemsCache.update (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IItemsCache.init (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IItemsCache - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.PrintCommand - **INHERITS** -> gui.game_control.achievements_earning_controller.Command (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.PrintCommand - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.PrintCommand.execute (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.RewardScreenCommand - **INHERITS** -> gui.game_control.achievements_earning_controller.Command (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.RewardScreenCommand - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.RewardScreenCommand.execute (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.initUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.setMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getSeenTrophiesAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.setPrevTrophy (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.setPrevAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getProgress (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getTrophiesAchievements (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.seeUnseenTrophiesAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getTrophiesAchievementsScore (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.setPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.setPrevCategoryData (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getShowHint (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getPrevPlayerCollectionProgress (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getUnseenAdvancedAchievements (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.seeUnseenAdvancedAchievement (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.setShowHint (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getCurrentScore (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getTotalUnseenAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getUnseenTrophiesAdvancedAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getTotalScore (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getMainAdvancedAchievementsPageVisited (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getAchievementByID (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievementsController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievementsController.getTotalAchievementsCount (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.replace_none_kwargs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.IAchievements20EarningController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.IAchievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievements20EarningController.pause (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.IAchievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.IAchievements20EarningController.resume (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.achievements_earning_controller.CommandQueueManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.CommandQueueManager - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandQueueManager.pause (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandQueueManager - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandQueueManager.saveCurrentChainTimestamp (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandQueueManager - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandQueueManager.executeNextCommand (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandQueueManager - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandQueueManager.resume (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandQueueManager - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandQueueManager.stop (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.CommandQueueManager - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.CommandQueueManager.pushChain (Runtime class dictionary)
- gui.game_control.achievements_earning_controller - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.game_control.achievements_earning_controller - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.game_control.achievements_earning_controller - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **INHERITS** -> skeletons.gui.game_control.IAchievements20EarningController (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__isEarningLockedByViews (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__onAchievementsEarned (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController.resume (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__onWindowStatusChanged (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController.fini (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__getDossierDescr (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController.onDisconnected (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__diffToCommands (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__removeControllerListeners (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__onArenaCreated (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController.pause (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__addControllerListeners (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__achievementsEarned (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__isEarningLockedByLayer (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController.onLobbyInited (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__clearQueue (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__addFlowListeners (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__removeFlowListeners (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.Achievements20EarningController - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.Achievements20EarningController._Achievements20EarningController__stop (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISystemMessages.init (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISystemMessages - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.ISystemMessages.proto (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISystemMessages.destroy (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.ISystemMessages - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.game_control.achievements_earning_controller - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- gui.game_control.achievements_earning_controller.SFWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.game_control.achievements_earning_controller.SFWindow - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.SFWindow.load (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.SFWindow._finalize (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.SFWindow._SFWindow__onViewDispose (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.SFWindow.setContent (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.SFWindow.wait (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.SFWindow.setViewLoaded (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.SFWindow.loadParams (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.SFWindow - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.SFWindow.showingStatus (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.SFWindow - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.SFWindow.getName (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.SFWindow.content (Runtime property descriptor)
- gui.game_control.achievements_earning_controller.SFWindow - **DECLARES_METHOD** -> gui.game_control.achievements_earning_controller.SFWindow.isParamsEqual (Runtime class dictionary)
- gui.game_control.achievements_earning_controller.SFWindow - **DECLARES_PROPERTY** -> gui.game_control.achievements_earning_controller.SFWindow.windowStatus (Runtime property descriptor)