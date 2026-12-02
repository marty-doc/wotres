# holiday_ops.gui.game_control.celebrity_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/holiday_ops.gui.game_control.celebrity_controller
- **Objects:** 140
- **Updated:** 2026-12-02 11:18:30

## Objects

### holiday_ops.gui.game_control.celebrity_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "CelebrityController", 
    "CelebrityQuestTokenParts", 
    "CurrentHOConstants", 
    "Event", 
    "EventManager", 
    "GuestQuestTokenActionType", 
    "GuestsQuestsConfigHelper", 
    "GuestsQuestsTokens", 
    "ICelebrityController", 
    "IHolidayOpsController", 
    "SyncDataKeys", 
    "_logger", 
    "absolute_import", 
    "checkAndNotifyAllDecorationReceived", 
    "dependency", 
    "g_clientUpdateManager", 
    "logging", 
    "parseCelebrityTokenActionType", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_CelebrityController__destroy", 
    "_CelebrityController__handleGuestQuestComplete", 
    "_CelebrityController__hoController", 
    "_CelebrityController__onCelebQuestCompleteCheck", 
    "_CelebrityController__onTokensUpdate", 
    "_CelebrityController__subscribe", 
    "_CelebrityController__unsubscribe", 
    "doActionByCelebActionToken", 
    "fini", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.ICelebrityController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController._CelebrityController__destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController._CelebrityController__handleGuestQuestComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName, questIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController._CelebrityController__onCelebQuestCompleteCheck

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController._CelebrityController__onTokensUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController._CelebrityController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController._CelebrityController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController.doActionByCelebActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController.getAllReceivedTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController.getAllTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController.getCompletedGuestQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController.isGuestQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController.isGuestQuestsCompletedFully

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "COMMANDER", 
    "DAY", 
    "DECAL", 
    "DIGIT_SEPARATOR", 
    "FULL_REWARD", 
    "FULL_SEAL", 
    "FULL_SEAL_TOKEN", 
    "INSCRIPTION", 
    "MARATHON_MASTERY_PREFIX", 
    "MARATHON_PREFIX", 
    "PREFIX", 
    "QUEST", 
    "QUEST_IDS", 
    "QUEST_TYPES", 
    "REROLL", 
    "REROLL_TOKEN", 
    "REWARD", 
    "REWARDS", 
    "SEAL", 
    "SEAL_TOKEN", 
    "SEPARATOR", 
    "STYLE", 
    "TYPE", 
    "_CelebrityQuestTokenParts__splitQuestID", 
    "getFullQuestIDSortKey", 
    "getFullQuestInfo", 
    "getFullQuestOrderInfo", 
    "getTypeFromFullQuestID", 
    "isBattleQuestID", 
    "isCelebrityFullQuestID", 
    "isDayQuestID", 
    "isRerollQuestsID", 
    "isRewardQuestID", 
    "makeQuestID", 
    "makeQuestIDFromDigits", 
    "makeQuestIDFromFullQuestID", 
    "makeQuestRerollToken", 
    "makeQuestRerollTokenByFullQuestID", 
    "makeRewardsQuestIDFromFullQuestID", 
    "makeRewardsQuestIDFromQuestID", 
    "makeUpcomingRewardsQuestID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.getFullQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.isBattleQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.isDayQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.isRerollQuestsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.isRewardQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeNum, questNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeQuestRerollToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.game_control.celebrity_controller.CurrentHOConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.Event

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear"
  ], 
  "bases": [
    "__builtin__.list"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_controller.EventManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EventManager__events", 
    "clear", 
    "hasAnyListener", 
    "register"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_controller.GuestQuestTokenActionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "ANIM", 
    "DECORATION", 
    "STORY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_getGuestsActionQuests", 
    "_getTokensRewardCount", 
    "getAnimatedGuestQuests", 
    "getDecorationGuestQuests", 
    "getGuestNameByQuest", 
    "getGuestQuestByQuestID", 
    "getGuestsActionTokens", 
    "getHOGuestsQuestsConfig", 
    "getHOQuestsByGuest", 
    "getQuestActionToken", 
    "getQuestIndex", 
    "getQuestPrice", 
    "getQuestsIDs", 
    "getQuestsWithRewards", 
    "getStoryGuestQuests", 
    "hasAnyAvailableGuestQuest", 
    "hasQuestID", 
    "isQuestAvailable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper._getGuestsActionQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper._getTokensRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getAnimatedGuestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getDecorationGuestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getGuestNameByQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getGuestQuestByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getGuestsActionTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getHOQuestsByGuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getQuestActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getQuestIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getQuestPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getQuestsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getQuestsWithRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getStoryGuestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.hasQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.isQuestAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens.generateDefaultActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens.getGuestCompletedTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens.getUIActionIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens.isActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.ICelebrityController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "doActionByCelebActionToken", 
    "getAllReceivedTokens", 
    "getAllTokens", 
    "getCompletedGuestQuestsCount", 
    "isGuestQuestCompleted", 
    "isGuestQuestsCompletedFully", 
    "onCelebActionTokenUpdated", 
    "onCelebCompletedTokensUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.ICelebrityController.doActionByCelebActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.ICelebrityController.getAllReceivedTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.ICelebrityController.getAllTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.ICelebrityController.getCompletedGuestQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.ICelebrityController.isGuestQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.ICelebrityController.isGuestQuestsCompletedFully

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Equipment and Consumables

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.SyncDataKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### holiday_ops.gui.game_control.celebrity_controller.checkAndNotifyAllDecorationReceived

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_controller.g_clientUpdateManager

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

### holiday_ops.gui.game_control.celebrity_controller.parseCelebrityTokenActionType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tokenID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- holiday_ops.gui.game_control.celebrity_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_controller.EventManager - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_controller.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_controller.EventManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.EventManager.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.EventManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.EventManager.register (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.ICelebrityController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **INHERITS** -> holiday_ops.skeletons.game_control.ICelebrityController (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController._CelebrityController__destroy (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController._CelebrityController__unsubscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController._CelebrityController__handleGuestQuestComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController._CelebrityController__onCelebQuestCompleteCheck (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController._CelebrityController__onTokensUpdate (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.CelebrityController._CelebrityController__subscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.CurrentHOConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_controller.SyncDataKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.gui.game_control.celebrity_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getDecorationGuestQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getQuestsIDs (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getQuestActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getStoryGuestQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.isQuestAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getQuestPrice (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getGuestNameByQuest (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getGuestQuestByQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getGuestsActionTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getHOQuestsByGuest (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper._getGuestsActionQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getAnimatedGuestQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getQuestsWithRewards (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.hasQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper.getQuestIndex (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsConfigHelper._getTokensRewardCount (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens - **INHERITS** -> holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_controller - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- holiday_ops.gui.game_control.celebrity_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.game_control.celebrity_controller.GuestQuestTokenActionType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_controller.Event - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_controller.Event.clear (Runtime class dictionary)