# holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank
- **Objects:** 67
- **Updated:** 2026-12-02 11:19:16

## Objects

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_piggy_bank.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AwardNotificationBase", 
    "FriendsState", 
    "GUI_ITEM_TYPE", 
    "HOPiggyBankMultipleRewards", 
    "HOPiggyBankSingleReward", 
    "HoPiggyBankMultipleRewardsModel", 
    "HoPiggyBankSingleRewardModel", 
    "IFriendServiceController", 
    "IItemsCache", 
    "absolute_import", 
    "backportTooltipDecorator", 
    "bonusesSortOrder", 
    "dependency", 
    "fromRawBonusesToBonuses", 
    "getPiggyBankBonusPacker", 
    "splitHugeBonuses"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase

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

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase._fillRewardsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsList, bonuses, sortMethod, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getBackNavigationDescription"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin", 
    "holiday_ops.gui.impl.lobby.states.BaseState"
  ]
}

**Additional Topics:** Social Features and Communication, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState"
}

**Additional Topics:** Social Features and Communication, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState"
}

**Additional Topics:** Social Features and Communication, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards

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
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_HOPiggyBankSingleReward__friendsService", 
    "_HOPiggyBankSingleReward__itemsCache", 
    "_HOPiggyBankSingleReward__onGoToFriends", 
    "_HOPiggyBankSingleReward__onStylePreview", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_hasBonusStyle", 
    "_onLoading", 
    "_update", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onGoToFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
}

**Additional Topics:** Social Features and Communication, User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
}

**Additional Topics:** User Interface, Vehicle Customization, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._hasBonusStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "additionalRewards", 
    "getAdditionalRewardsType"
  ], 
  "bases": [
    "holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.notifications.ho_piggy_bank_single_reward_model.HoPiggyBankSingleRewardModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel.additionalRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel.getAdditionalRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsButtonDisabled", 
    "getIsStyle", 
    "getRewardsType", 
    "onGoToFriends", 
    "onStylePreview", 
    "rewards", 
    "setIsButtonDisabled", 
    "setIsStyle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.getIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.getIsStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.setIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.setIsStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController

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

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController"
}

**Additional Topics:** Social Features and Communication, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache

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

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.backportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltipItemsName=_tooltips, dataExtractor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.bonusesSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.fromRawBonusesToBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawBonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.getPiggyBankBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.splitHugeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankMultipleRewards.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._canNavigate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._hasBonusStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onStylePreview (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onGoToFriends (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel - **INHERITS** -> holiday_ops.gui.impl.gen.view_models.views.lobby.holiday_ops.notifications.ho_piggy_bank_single_reward_model.HoPiggyBankSingleRewardModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel.additionalRewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel.getAdditionalRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankMultipleRewardsModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.AwardNotificationBase._fillRewardsList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.rewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.getIsStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.getIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.setIsStyle (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.getRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HoPiggyBankSingleRewardModel.setIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsStylePreviewMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.BaseState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState.getBackNavigationDescription (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.FriendsState._PARENT_CLS (Runtime class dictionary)