# holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards
- **Objects:** 69
- **Updated:** 2026-12-02 11:19:18

## Objects

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/receiving_awards.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ACTION_TO_STATES", 
    "AdditionalRewardsTooltip", 
    "AwardNotificationBase", 
    "ButtonActionType", 
    "EVENT_BUS_SCOPE", 
    "GuestTooltip", 
    "HOReceivingAwards", 
    "IItemsCache", 
    "InitialNotificationEvent", 
    "NyGiftMachineTokenTooltip", 
    "NyMarketplaceTokenTooltip", 
    "R", 
    "ReceivingRewardsModel", 
    "_FIRST_LVL", 
    "absolute_import", 
    "backportTooltipDecorator", 
    "bonusesSortOrder", 
    "customSplitBonuses", 
    "dependency", 
    "events", 
    "findFirst", 
    "first", 
    "fromRawBonusesToBonuses", 
    "g_currentVehicle", 
    "g_eventBus", 
    "getButtonAction", 
    "getChallengeBonusPacker", 
    "isAcceptableState", 
    "isPlayerAccount", 
    "splitHugeBonuses"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillBonusesArray", 
    "_getHeader", 
    "_getHeaderCount", 
    "_getHeaderWithCount", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._fillBonusesArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonusModels, array)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._getHeaderWithCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase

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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase._fillRewardsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardsList, bonuses, sortMethod, packer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ButtonActionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "TOEVENT", 
    "TOGIFTMACHINE", 
    "TOMARKERTPLACE", 
    "TOREWARDS", 
    "TOSACKOWNER", 
    "UNDEFINED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ButtonActionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ButtonActionType"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.EVENT_BUS_SCOPE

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

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_GuestTooltip__getGuestType", 
    "_GuestTooltip__guestType", 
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

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip._GuestTooltip__getGuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_HOReceivingAwards__getRewardsAwards", 
    "_HOReceivingAwards__itemsCache", 
    "_HOReceivingAwards__processVehicleChange", 
    "_HOReceivingAwards__setRewards", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_onClick", 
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

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._HOReceivingAwards__getRewardsAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._HOReceivingAwards__processVehicleChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards"
}

**Additional Topics:** User Interface, Platform and System Integration, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._HOReceivingAwards__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards"
}

**Additional Topics:** User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache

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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.InitialNotificationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "INITIAL_NOTIFICATION_SHOWN"
  ], 
  "bases": [
    "gui.shared.event_bus.SharedEvent"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip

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

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyMarketplaceTokenTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel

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

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getButtonAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getHugeRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.hugeRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.rewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.setButtonAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.setIsButtonDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards._FIRST_LVL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.backportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltipItemsName=_tooltips, dataExtractor=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.bonusesSortOrder

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonus)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.customSplitBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.fromRawBonusesToBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rawBonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.getButtonAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (level, bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.getChallengeBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.isAcceptableState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbEntity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.isPlayerAccount

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.splitHugeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.GuestTooltip._GuestTooltip__getGuestType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyGiftMachineTokenTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._getHeaderWithCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AdditionalRewardsTooltip._fillBonusesArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel - **INHERITS** -> gui.impl.gen.view_models.common.notification_base_model.NotificationBaseModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.rewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.setLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.setButtonAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getHugeRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.hugeRewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getButtonAction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.getRewardsType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ReceivingRewardsModel.setIsButtonDisabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.NyMarketplaceTokenTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ButtonActionType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ButtonActionType - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.ButtonActionType._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.AwardNotificationBase._fillRewardsList (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.InitialNotificationEvent - **INHERITS** -> gui.shared.event_bus.SharedEvent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._canNavigate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._HOReceivingAwards__getRewardsAwards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._HOReceivingAwards__processVehicleChange (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.HOReceivingAwards._HOReceivingAwards__setRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.gf_notifications.receiving_awards.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)