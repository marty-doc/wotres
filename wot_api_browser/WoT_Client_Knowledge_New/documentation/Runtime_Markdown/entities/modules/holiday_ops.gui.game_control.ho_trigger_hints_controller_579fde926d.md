# holiday_ops.gui.game_control.ho_trigger_hints_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/holiday_ops.gui.game_control.ho_trigger_hints_controller
- **Objects:** 178
- **Updated:** 2026-12-02 11:18:33

## Objects

### holiday_ops.gui.game_control.ho_trigger_hints_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/game_control/ho_trigger_hints_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "Event", 
    "GuestsQuestsConfigHelper", 
    "GuestsQuestsTokens", 
    "HOObjects", 
    "HOTabBarChallengeView", 
    "HOWidgetTopMenu", 
    "HolidayOps", 
    "HolidayOpsTriggerHintsController", 
    "ICelebrityController", 
    "ICelebritySceneController", 
    "IFriendServiceController", 
    "IHolidayOpsController", 
    "IHolidayOpsTriggerHintsController", 
    "IItemsCache", 
    "IntEnum", 
    "SECONDS_IN_DAY", 
    "SyncDataKeys", 
    "TriggerHintsStates", 
    "ZERO_LEVEL", 
    "absolute_import", 
    "checkKeys", 
    "dependency", 
    "division", 
    "fillStringsArray", 
    "getHolidayOpsSetting", 
    "ho_time_utils", 
    "typing", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper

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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper._getGuestsActionQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper._getTokensRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getAnimatedGuestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getDecorationGuestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getGuestNameByQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getGuestQuestByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getGuestsActionTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getHOQuestsByGuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestsWithRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getStoryGuestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.hasQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.isQuestAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens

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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.generateDefaultActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.getGuestCompletedTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.getUIActionIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.isActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HOObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HOTabBarChallengeView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "GUEST_A", 
    "HEADQUARTERS", 
    "SACK_OWNER", 
    "TOURNAMENT", 
    "TOURNAMENT_COMPLETED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HOWidgetTopMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ALL_FRIEND_HANGAR", 
    "ALL_PLAYER_HANGAR", 
    "CHALLENGE", 
    "FRIENDS", 
    "FRIEND_CHALLENGE", 
    "FRIEND_GLADE", 
    "GIFT_MACHINE", 
    "GLADE", 
    "MARKETPLACE", 
    "REWARDS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOps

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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_HolidayOpsTriggerHintsController__celebrityController", 
    "_HolidayOpsTriggerHintsController__celebritySceneController", 
    "_HolidayOpsTriggerHintsController__challengeSidebarTriggerHints", 
    "_HolidayOpsTriggerHintsController__checkAnyRequirements", 
    "_HolidayOpsTriggerHintsController__checkForDecorationZonesRequirements", 
    "_HolidayOpsTriggerHintsController__checkForResourcesRequirements", 
    "_HolidayOpsTriggerHintsController__checkIsEnoughToBuy", 
    "_HolidayOpsTriggerHintsController__clear", 
    "_HolidayOpsTriggerHintsController__friendService", 
    "_HolidayOpsTriggerHintsController__gladeSidebarTriggerHints", 
    "_HolidayOpsTriggerHintsController__hoController", 
    "_HolidayOpsTriggerHintsController__initialize", 
    "_HolidayOpsTriggerHintsController__onDataUpdated", 
    "_HolidayOpsTriggerHintsController__onFriendHangarEnter", 
    "_HolidayOpsTriggerHintsController__onFriendHangarExit", 
    "_HolidayOpsTriggerHintsController__updateState", 
    "checkForGuestARequirements", 
    "checkForMarketplaceRequirements", 
    "checkForTournamentRequirements", 
    "getActiveMenuTabs", 
    "hide", 
    "onDisconnected", 
    "onLobbyInited", 
    "onStateChanged", 
    "setActiveSidebarTabs", 
    "triggerHintsState"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__challengeSidebarTriggerHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkAnyRequirements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkForDecorationZonesRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkForResourcesRequirements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkIsEnoughToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nextLevelDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__clear

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__gladeSidebarTriggerHints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keys, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__onFriendHangarEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__onFriendHangarExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.checkForGuestARequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.checkForTournamentRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.getActiveMenuTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.setActiveSidebarTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, menuName, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.triggerHintsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController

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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.doActionByCelebActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.getAllReceivedTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.getAllTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.getCompletedGuestQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.isGuestQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.isGuestQuestsCompletedFully

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController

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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.completedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.completedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.fullyCompletedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.fullyCompletedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.hasNewCompletedQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.isChallengeCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.isInChallengeView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.marathonQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.onEnterChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.onExitChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.quests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.questsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "addBestFriend", 
    "bestFriendList", 
    "collectFriendResources", 
    "deleteBestFriend", 
    "enterFriendHangar", 
    "friendHangarSpaId", 
    "friendList", 
    "getBestFriendsResourceData", 
    "getFriendCollectingCooldownTime", 
    "getFriendName", 
    "getFriendState", 
    "getFriendTokens", 
    "hasBeenUpdatedOnce", 
    "isFriendOnline", 
    "isInFriendHangar", 
    "isServiceEnabled", 
    "leaveFriendHangar", 
    "maxBestFriendsCount", 
    "onBestFriendsUpdated", 
    "onFriendHangarEnter", 
    "onFriendHangarExit", 
    "onFriendServiceStateChanged", 
    "onSwitchFriendCollectingState", 
    "preLeaveFriendHangar", 
    "updateFriendList"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController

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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Maps and Environment

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Missions and Objectives

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Social Features and Communication

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Battle Interface and HUD

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Equipment and Consumables

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Equipment and Consumables

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "checkForGuestARequirements", 
    "checkForMarketplaceRequirements", 
    "checkForTournamentRequirements", 
    "getActiveMenuTabs", 
    "hide", 
    "onStateChanged", 
    "setActiveSidebarTabs", 
    "triggerHintsState"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.checkForGuestARequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.checkForTournamentRequirements

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.getActiveMenuTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.setActiveSidebarTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, menuName, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.triggerHintsState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache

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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.IntEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.IntEnum"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.ho_trigger_hints_controller.SECONDS_IN_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.SyncDataKeys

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

### holiday_ops.gui.game_control.ho_trigger_hints_controller.TriggerHintsStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "DECORATION_ZONES", 
    "GUESTA", 
    "MARKETPLACE", 
    "NONE", 
    "RESOURCES", 
    "TOURNAMENT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.TriggerHintsStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.game_control.ho_trigger_hints_controller.TriggerHintsStates"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### holiday_ops.gui.game_control.ho_trigger_hints_controller.ZERO_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.fillStringsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (strings, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.getHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### holiday_ops.gui.game_control.ho_trigger_hints_controller.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- holiday_ops.gui.game_control.ho_trigger_hints_controller.TriggerHintsStates - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.TriggerHintsStates - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.TriggerHintsStates._member_type_ (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IntEnum - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IntEnum._member_type_ (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.SyncDataKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getDecorationGuestQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestsIDs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getStoryGuestQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.isQuestAvailable (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestPrice (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getGuestNameByQuest (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getGuestQuestByQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getGuestsActionTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getHOQuestsByGuest (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper._getGuestsActionQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getAnimatedGuestQuests (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestsWithRewards (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.hasQuestID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper.getQuestIndex (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsConfigHelper._getTokensRewardCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HOWidgetTopMenu - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HOObjects - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens - **INHERITS** -> holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HOTabBarChallengeView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **INHERITS** -> holiday_ops.skeletons.game_control.IHolidayOpsTriggerHintsController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.checkForMarketplaceRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__challengeSidebarTriggerHints (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.getActiveMenuTabs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkForDecorationZonesRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__gladeSidebarTriggerHints (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__initialize (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkForResourcesRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.hide (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__onFriendHangarEnter (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.onLobbyInited (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__clear (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkIsEnoughToBuy (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.checkForTournamentRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.onStateChanged (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__checkAnyRequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.checkForGuestARequirements (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__updateState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.setActiveSidebarTabs (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__onFriendHangarExit (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController.triggerHintsState (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.HolidayOpsTriggerHintsController._HolidayOpsTriggerHintsController__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.game_control.ho_trigger_hints_controller.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.game_control.ho_trigger_hints_controller - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_trigger_hints_controller - **IMPORTS** -> holiday_ops.helpers.ho_time_utils (Runtime module namespace reference)
- holiday_ops.gui.game_control.ho_trigger_hints_controller - **IMPORTS** -> Event (Runtime module namespace reference)