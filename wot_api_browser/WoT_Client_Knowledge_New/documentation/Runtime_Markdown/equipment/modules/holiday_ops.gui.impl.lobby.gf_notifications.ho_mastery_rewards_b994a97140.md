# holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards
- **Objects:** 27
- **Updated:** 2026-12-02 11:19:15

## Objects

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/ho_mastery_rewards.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "AwardNotificationBase", 
    "HOMasteryRewards", 
    "ReceivingRewardsModel", 
    "absolute_import", 
    "backportTooltipDecorator", 
    "fromRawBonusesToBonuses", 
    "getMasteryProgressionBonusPacker", 
    "packBonusModelAndTooltipData"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase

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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase._fillRewardsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsList, bonuses, sortMethod, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_HOMasteryRewards__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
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

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._HOMasteryRewards__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getButtonAction", 
    "getHugeRewardsType", 
    "getIsButtonDisabled", 
    "getLevel", 
    "getRewardsType", 
    "hugeRewards", 
    "onClick", 
    "rewards", 
    "setButtonAction", 
    "setIsButtonDisabled", 
    "setLevel"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getButtonAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getHugeRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.hugeRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.setButtonAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.setIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.backportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltipItemsName=_tooltips, dataExtractor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Python API and Object Model, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.fromRawBonusesToBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawBonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.getMasteryProgressionBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.AwardNotificationBase._fillRewardsList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.HOMasteryRewards._HOMasteryRewards__setRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.rewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.setButtonAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getHugeRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.hugeRewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getButtonAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.getRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_mastery_rewards.ReceivingRewardsModel.setIsButtonDisabled (Runtime class dictionary)