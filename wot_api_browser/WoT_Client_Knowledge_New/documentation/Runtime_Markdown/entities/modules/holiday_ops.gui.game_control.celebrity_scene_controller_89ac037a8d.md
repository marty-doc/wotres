# holiday_ops.gui.game_control.celebrity_scene_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/holiday_ops.gui.game_control.celebrity_scene_controller
- **Objects:** 174
- **Updated:** 2026-12-02 11:18:31

## Objects

### holiday_ops.gui.game_control.celebrity_scene_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/game_control/celebrity_scene_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "CONFIG_NAME", 
    "CelebrityConsts", 
    "CelebrityQuestTokenParts", 
    "CelebritySceneController", 
    "Event", 
    "EventManager", 
    "HolidayOps", 
    "ICelebritySceneController", 
    "IEventsCache", 
    "IItemsCache", 
    "ILobbyContext", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "getCelebrityMarathonQuests", 
    "getCelebrityQuestByFullID", 
    "getCelebrityQuestCount", 
    "getCelebrityTokens", 
    "getHolidayOpsSetting", 
    "iterAllTypeCelebrityActiveQuestsIDs", 
    "logging", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CONFIG_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

ho_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "CONFIG_NAME", 
    "QUEST_COUNT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts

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

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getFullQuestIDSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getFullQuestInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getFullQuestOrderInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getTypeFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isBattleQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isCelebrityFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isDayQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isRerollQuestsID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isRewardQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestIDFromDigits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeNum, questNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestRerollToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, fullQuestID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_CelebritySceneController__completedDayQuestsMask", 
    "_CelebritySceneController__completedQuestsCount", 
    "_CelebritySceneController__destroy", 
    "_CelebritySceneController__eventsCache", 
    "_CelebritySceneController__eventsManager", 
    "_CelebritySceneController__isInChallengeView", 
    "_CelebritySceneController__itemsCache", 
    "_CelebritySceneController__lobbyContext", 
    "_CelebritySceneController__marathonQuests", 
    "_CelebritySceneController__onServerSettingsChange", 
    "_CelebritySceneController__onSyncCompleted", 
    "_CelebritySceneController__quests", 
    "_CelebritySceneController__questsCount", 
    "_CelebritySceneController__subscribe", 
    "_CelebritySceneController__tokens", 
    "_CelebritySceneController__unsubscribe", 
    "_CelebritySceneController__updateQuests", 
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fini", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isCelebrityQuestsCompleted", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onLobbyInited", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.ICelebritySceneController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__onSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__subscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__unsubscribe

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__updateQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.completedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.completedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.fullyCompletedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.fullyCompletedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.hasNewCompletedQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.isCelebrityQuestsCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.isChallengeCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.isInChallengeView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.marathonQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onEnterChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onExitChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.quests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.questsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.Event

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

### holiday_ops.gui.game_control.celebrity_scene_controller.Event.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.Event"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.EventManager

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

### holiday_ops.gui.game_control.celebrity_scene_controller.EventManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.EventManager.hasAnyListener

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.EventManager"
}

**Additional Topics:** Events and Handlers, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.EventManager.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.EventManager"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.HolidayOps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "completedDayQuestsMask", 
    "completedQuestsCount", 
    "fullyCompletedDayQuestsMask", 
    "fullyCompletedQuestsCount", 
    "hasNewCompletedQuests", 
    "isChallengeCompleted", 
    "isInChallengeView", 
    "marathonQuests", 
    "onEnterChallenge", 
    "onExitChallenge", 
    "onQuestsUpdated", 
    "quests", 
    "questsCount", 
    "tokens"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.completedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.completedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.fullyCompletedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.fullyCompletedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.hasNewCompletedQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.isChallengeCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.isInChallengeView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.marathonQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.onEnterChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.onExitChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.quests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.questsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Missions and Objectives, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Progression and Economy

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext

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

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.celebrity_scene_controller._logger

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

### holiday_ops.gui.game_control.celebrity_scene_controller.getCelebrityMarathonQuests

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.getCelebrityQuestByFullID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.getCelebrityQuestCount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.celebrity_scene_controller.getCelebrityTokens

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.getHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.celebrity_scene_controller.iterAllTypeCelebrityActiveQuestsIDs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

## Relationships

- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getFullQuestOrderInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isRerollQuestsID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isRewardQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isDayQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts._CelebrityQuestTokenParts__splitQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestRerollToken (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getFullQuestInfo (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeUpcomingRewardsQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getFullQuestIDSortKey (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isBattleQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestRerollTokenByFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.isCelebrityFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeRewardsQuestIDFromQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.getTypeFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeQuestIDFromDigits (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityQuestTokenParts.makeRewardsQuestIDFromFullQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebrityConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.update (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **INHERITS** -> holiday_ops.skeletons.game_control.ICelebritySceneController (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__onServerSettingsChange (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__updateQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__destroy (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__subscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.isCelebrityQuestsCompleted (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__onSyncCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController._CelebritySceneController__unsubscribe (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.CelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.gui.game_control.celebrity_scene_controller.EventManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.EventManager - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.EventManager.hasAnyListener (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.EventManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.EventManager.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.EventManager - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.EventManager.register (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.dailyQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getGroups (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.prefetcher (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getActiveQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAllQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.questsProgress (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getCompensation (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getBattleQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.isStarted (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getCurrentEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.start (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getPremiumQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getMotiveQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getDailyQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.stop (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getActionEntities (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getRankedQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.init (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAllEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.clear (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getHiddenQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestByID (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAffectedAction (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getProgressiveReward (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getRentAction (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getEconomicsAction (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getActions (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.update (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getPersonalMissions (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getItemAction (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getBoosterAction (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IEventsCache.getFutureEvents (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.celebrity_scene_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.celebrity_scene_controller.Event - **INHERITS** -> __builtin__.list (Runtime class __bases__)
- holiday_ops.gui.game_control.celebrity_scene_controller.Event - **DECLARES_METHOD** -> holiday_ops.gui.game_control.celebrity_scene_controller.Event.clear (Runtime class dictionary)