# holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards
- **Objects:** 84
- **Updated:** 2026-12-02 11:19:15

## Objects

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_challenge_rewards.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "ADDITIONAL_BONUS_NAME_GETTERS", 
    "Array", 
    "AwardNotificationBase", 
    "BONUSES_ORDER", 
    "BONUS_NAME_GETTERS", 
    "HOChallengeRewards", 
    "HoChallengeRewardsModel", 
    "ICelebritySceneController", 
    "MAX_ADD_REWARDS", 
    "MAX_HUGE_REWARDS", 
    "NyGiftMachineTokenTooltip", 
    "R", 
    "_VALUABLE_BONUSES_NAMES", 
    "_VALUABLE_BONUSES_ORDER", 
    "_bonusesSortOrder", 
    "_isModernizedBonus", 
    "absolute_import", 
    "backportTooltipDecorator", 
    "challengeNotificationBonusSortOrder", 
    "checkAnyValuableBonus", 
    "dependency", 
    "fillViewModelsArray", 
    "first", 
    "formatedBonusSortOrder", 
    "fromRawBonusesToBonuses", 
    "getAdvancedBonusName", 
    "getChallengeBonusPacker", 
    "hoCreateToolTipContentDecorator", 
    "isBonusInOrder", 
    "isValuableBonus", 
    "isValuableBonusModel", 
    "packBonusModelAndTooltipData", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "addArray", 
    "addBool", 
    "addMap", 
    "addNumber", 
    "addReal", 
    "addResource", 
    "addString", 
    "addViewModel", 
    "clear", 
    "getValue", 
    "invalidate", 
    "remove", 
    "removeValues", 
    "reserve", 
    "setArray", 
    "setBool", 
    "setMap", 
    "setNumber", 
    "setReal", 
    "setResource", 
    "setString", 
    "setViewModel", 
    "slots", 
    "transaction"
  ], 
  "bases": [
    "typing.Iterable"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Security and Validation, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.removeValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, indexes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.reserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, capacity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication, Store and Purchases

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.AwardNotificationBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillRewardsList", 
    "_onClick"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.AwardNotificationBase._fillRewardsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsList, bonuses, sortMethod, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.AwardNotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.AwardNotificationBase._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.AwardNotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HOChallengeRewards__celebritySceneController", 
    "_HOChallengeRewards__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "_update", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards._HOChallengeRewards__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getCelebrity", 
    "getCompletedQuestsQuantity", 
    "getQuestsQuantity", 
    "getTotalQuestsQuantity", 
    "getType", 
    "setCelebrity", 
    "setCompletedQuestsQuantity", 
    "setQuestsQuantity", 
    "setTotalQuestsQuantity", 
    "setType"
  ], 
  "bases": [
    "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.notifications.receiving_rewards_model.ReceivingRewardsModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.getCelebrity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.getCompletedQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.getQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.getTotalQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.setCelebrity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.setCompletedQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.setQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.setTotalQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController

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

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.completedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.completedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.fullyCompletedDayQuestsMask

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.fullyCompletedQuestsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.hasNewCompletedQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.isChallengeCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.isInChallengeView

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** User Interface, Entities and Components, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.marathonQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.onEnterChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.onExitChallenge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.quests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.questsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.tokens

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.MAX_ADD_REWARDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.MAX_HUGE_REWARDS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.NyGiftMachineTokenTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.NyGiftMachineTokenTooltip._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.NyGiftMachineTokenTooltip"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.NyGiftMachineTokenTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.NyGiftMachineTokenTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards._bonusesSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards._isModernizedBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.backportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltipItemsName=_tooltips, dataExtractor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Python API and Object Model, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.challengeNotificationBonusSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.checkAnyValuableBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.formatedBonusSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, bonusOrder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.fromRawBonusesToBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawBonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.getAdvancedBonusName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.getChallengeBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.hoCreateToolTipContentDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Python API and Object Model, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.isBonusInOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus, bonusOrder)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.isValuableBonus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.isValuableBonusModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards - **IMPORTS** -> typing (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.AwardNotificationBase - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.AwardNotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.AwardNotificationBase._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.AwardNotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.AwardNotificationBase._fillRewardsList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HOChallengeRewards._HOChallengeRewards__setRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel - **INHERITS** -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.notifications.receiving_rewards_model.ReceivingRewardsModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.getQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.setQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.getTotalQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.setCelebrity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.getCelebrity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.getCompletedQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.setTotalQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.HoChallengeRewardsModel.setCompletedQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.NyGiftMachineTokenTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.NyGiftMachineTokenTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.NyGiftMachineTokenTooltip._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.NyGiftMachineTokenTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.NyGiftMachineTokenTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **INHERITS** -> typing.Iterable (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.invalidate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.addNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.transaction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.removeValues (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.remove (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array._gorg (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.setArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.Array.reserve (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.onExitChallenge (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.isInChallengeView (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.fullyCompletedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.completedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.isChallengeCompleted (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.hasNewCompletedQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.tokens (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.marathonQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.completedQuestsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.quests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.questsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.fullyCompletedDayQuestsMask (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_challenge_rewards.ICelebritySceneController.onEnterChallenge (Runtime class dictionary)