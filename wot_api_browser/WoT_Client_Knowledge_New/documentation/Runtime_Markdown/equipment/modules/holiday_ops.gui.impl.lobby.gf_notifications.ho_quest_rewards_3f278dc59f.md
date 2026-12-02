# holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards
- **Objects:** 52
- **Updated:** 2026-12-02 11:19:16

## Objects

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_quest_rewards.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AwardNotificationBase", 
    "DecorationTooltip", 
    "GuestsQuestsTokens", 
    "HOQuestReward", 
    "HoChallengeRewardsModel", 
    "ICelebrityController", 
    "NyEconomicBonusTooltip", 
    "NyGiftMachineTokenTooltip", 
    "R", 
    "Type", 
    "absolute_import", 
    "backportTooltipDecorator", 
    "dependency", 
    "flashObject2Dict", 
    "getHOCelebrityGuestRewardBonuses", 
    "guestQuestBonusSortOrder"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase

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

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase._fillRewardsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsList, bonuses, sortMethod, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_DecorationTooltip__hoController", 
    "_DecorationTooltip__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens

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

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.generateDefaultActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.getGuestCompletedTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.getUIActionIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.isActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HOQuestReward__celebrityController", 
    "_HOQuestReward__setRewards", 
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

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward._HOQuestReward__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getCelebrity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getCompletedQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getTotalQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setCelebrity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setCompletedQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setTotalQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController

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

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.doActionByCelebActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.getAllReceivedTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.getAllTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.getCompletedGuestQuestsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.isGuestQuestCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.isGuestQuestsCompletedFully

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, guestNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_NyEconomicBonusTooltip__updateEconomicBonus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip._NyEconomicBonusTooltip__updateEconomicBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip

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

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CHALLENGE", 
    "QUEST", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.Type._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.Type"
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.backportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltipItemsName=_tooltips, dataExtractor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Python API and Object Model

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.flashObject2Dict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.getHOCelebrityGuestRewardBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.guestQuestBonusSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Missions and Objectives, Progression and Economy, Social Features and Communication

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip._NyEconomicBonusTooltip__updateEconomicBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyEconomicBonusTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.DecorationTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel - **INHERITS** -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.notifications.receiving_rewards_model.ReceivingRewardsModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getTotalQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setCelebrity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getCelebrity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.getCompletedQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setTotalQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HoChallengeRewardsModel.setCompletedQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.NyGiftMachineTokenTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.AwardNotificationBase._fillRewardsList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens - **INHERITS** -> holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.HOQuestReward._HOQuestReward__setRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.Type - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.Type - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.Type._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.getAllTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.getAllReceivedTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.isGuestQuestsCompletedFully (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.isGuestQuestCompleted (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.getCompletedGuestQuestsCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_quest_rewards.ICelebrityController.doActionByCelebActionToken (Runtime class dictionary)