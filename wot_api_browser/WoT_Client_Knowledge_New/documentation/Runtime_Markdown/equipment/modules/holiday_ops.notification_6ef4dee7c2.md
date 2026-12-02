# holiday_ops.notification

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.notification
- **Objects:** 142
- **Updated:** 2026-12-02 11:19:49

## Objects

### holiday_ops.notification

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/notification/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "HOAttached3DRewards", 
    "HOChallengeRewards", 
    "HOFriendResourceReminderListener", 
    "HOGiftMachineAvailableHandler", 
    "HOMarketplaceAvailableHandler", 
    "HOMarketplaceAvailableListener", 
    "HOMasteryRewards", 
    "HONewRewardKit", 
    "HONoFriendResourceReminderListener", 
    "HOPiggyBankMultipleRewards", 
    "HOPiggyBankSingleReward", 
    "HOQuestReward", 
    "HOReceivingAwards", 
    "HOResourceReminderListener", 
    "HOResourcesReminder", 
    "HOSackOwnerReminder", 
    "HOSackOwnerReminderListener", 
    "HOSackRareLoot", 
    "HolidayOpsGFNotificationTemplates", 
    "LootBoxConfigListener", 
    "R", 
    "SackOwnerMissionCompleted", 
    "absolute_import", 
    "actions_handlers", 
    "decorators", 
    "listeners", 
    "registerGamefaceNotifications", 
    "registerHONotifications", 
    "registerNotificationsActionsHandlers", 
    "registerNotificationsListeners"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOAttached3DRewards

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_HOAttached3DRewards__customizationService", 
    "_HOAttached3DRewards__gfNotificationController", 
    "_HOAttached3DRewards__onGoToExterior", 
    "_HOAttached3DRewards__onGoToGarage", 
    "_HOAttached3DRewards__prepareRawData", 
    "_HOAttached3DRewards__setRewards", 
    "_HOAttached3DRewards__settingsCore", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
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

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__onGoToExterior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__onGoToGarage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

**Additional Topics:** Hangar and Garage, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__prepareRawData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rawData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOAttached3DRewards._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOAttached3DRewards._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOAttached3DRewards._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOAttached3DRewards.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOAttached3DRewards.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOAttached3DRewards.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOAttached3DRewards"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOChallengeRewards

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

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOChallengeRewards._HOChallengeRewards__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOChallengeRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOChallengeRewards._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOChallengeRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOChallengeRewards._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOChallengeRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOChallengeRewards.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOChallengeRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOChallengeRewards.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOChallengeRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOChallengeRewards.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOChallengeRewards"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOFriendResourceReminderListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MSG_ID", 
    "_HOFriendResourceReminderListener__friendController", 
    "_HOFriendResourceReminderListener__friendStateChanged", 
    "_HOFriendResourceReminderListener__hoController", 
    "_HOFriendResourceReminderListener__settingsCore", 
    "_HOFriendResourceReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "createCtx", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.HOFriendResourceReminderListener._HOFriendResourceReminderListener__friendStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDefaultState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.HOFriendResourceReminderListener._HOFriendResourceReminderListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Resources and Configuration

### holiday_ops.notification.HOFriendResourceReminderListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.HOFriendResourceReminderListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.HOFriendResourceReminderListener.createCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (res)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.HOFriendResourceReminderListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.HOFriendResourceReminderListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.HOGiftMachineAvailableHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_HOGiftMachineAvailableHandler__friendController", 
    "_HOGiftMachineAvailableHandler__gfNotificationController", 
    "_HOGiftMachineAvailableHandler__giftMachineCtrl", 
    "_HOGiftMachineAvailableHandler__hoController", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.ActionHandler", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOGiftMachineAvailableHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOGiftMachineAvailableHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOGiftMachineAvailableHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOGiftMachineAvailableHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOGiftMachineAvailableHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOGiftMachineAvailableHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOMarketplaceAvailableHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_HOMarketplaceAvailableHandler__friendController", 
    "_HOMarketplaceAvailableHandler__gfNotificationController", 
    "_HOMarketplaceAvailableHandler__hoController", 
    "getActions", 
    "getNotType", 
    "handleAction"
  ], 
  "bases": [
    "notification.actions_handlers.NavigationDisabledActionHandler", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOMarketplaceAvailableHandler.getActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOMarketplaceAvailableHandler.getNotType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOMarketplaceAvailableHandler.handleAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, entityID, action)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableHandler"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOMarketplaceAvailableListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "MSG_ID", 
    "_HOMarketplaceAvailableListener__hoController", 
    "_HOMarketplaceAvailableListener__isMarketplaceAvailable", 
    "_HOMarketplaceAvailableListener__onTokensUpdated", 
    "_HOMarketplaceAvailableListener__tryNotify", 
    "_createDecorator", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__isMarketplaceAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__onTokensUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOMarketplaceAvailableListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.HOMarketplaceAvailableListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOMarketplaceAvailableListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMarketplaceAvailableListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOMasteryRewards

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

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOMasteryRewards._HOMasteryRewards__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMasteryRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOMasteryRewards._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMasteryRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOMasteryRewards._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMasteryRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOMasteryRewards._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMasteryRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOMasteryRewards.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOMasteryRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOMasteryRewards.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOMasteryRewards"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HONewRewardKit

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_HONewRewardKit__itemsCache", 
    "_HONewRewardKit__lobbyContext", 
    "_HONewRewardKit__lootBoxesCtrl", 
    "_HONewRewardKit__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HONewRewardKit._HONewRewardKit__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HONewRewardKit"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HONewRewardKit._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HONewRewardKit"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HONewRewardKit._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HONewRewardKit"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HONewRewardKit._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HONewRewardKit"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HONewRewardKit.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HONewRewardKit"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HONoFriendResourceReminderListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "MSG_ID", 
    "_HONoFriendResourceReminderListener__friendController", 
    "_HONoFriendResourceReminderListener__hoController", 
    "_HONoFriendResourceReminderListener__onSwitchView", 
    "_HONoFriendResourceReminderListener__settingsCore", 
    "_HONoFriendResourceReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "createCtx", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__onSwitchView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, User Interface, Resources and Configuration

### holiday_ops.notification.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication, Resources and Configuration

### holiday_ops.notification.HONoFriendResourceReminderListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.HONoFriendResourceReminderListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.HONoFriendResourceReminderListener.createCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.HONoFriendResourceReminderListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.HONoFriendResourceReminderListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HONoFriendResourceReminderListener"
}

**Additional Topics:** Social Features and Communication, Events and Handlers, Resources and Configuration

### holiday_ops.notification.HOPiggyBankMultipleRewards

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

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOPiggyBankMultipleRewards._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOPiggyBankMultipleRewards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOPiggyBankMultipleRewards.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOPiggyBankMultipleRewards"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOPiggyBankSingleReward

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

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onGoToFriends

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

**Additional Topics:** Social Features and Communication, Progression and Economy

### holiday_ops.notification.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

**Additional Topics:** Vehicle Customization, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOPiggyBankSingleReward._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOPiggyBankSingleReward._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

**Additional Topics:** Events and Handlers, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOPiggyBankSingleReward._hasBonusStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

**Additional Topics:** Vehicle Customization, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOPiggyBankSingleReward._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOPiggyBankSingleReward._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOPiggyBankSingleReward.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOPiggyBankSingleReward.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOPiggyBankSingleReward"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOQuestReward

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

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOQuestReward._HOQuestReward__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOQuestReward"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOQuestReward._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOQuestReward"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOQuestReward._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOQuestReward"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOQuestReward.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOQuestReward"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOQuestReward.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOQuestReward"
}

**Additional Topics:** Missions and Objectives, Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOQuestReward.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOQuestReward"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Progression and Economy

### holiday_ops.notification.HOReceivingAwards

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

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOReceivingAwards._HOReceivingAwards__getRewardsAwards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOReceivingAwards._HOReceivingAwards__processVehicleChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

**Additional Topics:** Platform and System Integration, Social Features and Communication, Vehicles

### holiday_ops.notification.HOReceivingAwards._HOReceivingAwards__setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

**Additional Topics:** Progression and Economy, Social Features and Communication

### holiday_ops.notification.HOReceivingAwards._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOReceivingAwards._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOReceivingAwards._onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOReceivingAwards._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOReceivingAwards._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOReceivingAwards.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOReceivingAwards.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOReceivingAwards.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOReceivingAwards"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.notification.HOResourceReminderListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "MSG_ID", 
    "_HOResourceReminderListener__friendController", 
    "_HOResourceReminderListener__hoController", 
    "_HOResourceReminderListener__settingsCore", 
    "_HOResourceReminderListener__tryNotify", 
    "_createDecorator", 
    "_createNotificationData", 
    "createCtx", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.HOResourceReminderListener._HOResourceReminderListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.HOResourceReminderListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.HOResourceReminderListener._createNotificationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, **ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.HOResourceReminderListener.createCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.HOResourceReminderListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.HOResourceReminderListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOResourceReminderListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.HOResourcesReminder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_HOResourcesReminder__enterFriendHangar", 
    "_HOResourcesReminder__friendsService", 
    "_HOResourcesReminder__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_navigateToNy", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### holiday_ops.notification.HOResourcesReminder._HOResourcesReminder__enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Hangar and Garage

### holiday_ops.notification.HOResourcesReminder._HOResourcesReminder__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### holiday_ops.notification.HOResourcesReminder._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### holiday_ops.notification.HOResourcesReminder._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOResourcesReminder._navigateToNy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### holiday_ops.notification.HOResourcesReminder._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication

### holiday_ops.notification.HOResourcesReminder.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOResourcesReminder"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.notification.HOSackOwnerReminder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_HOSackOwnerReminder__friendController", 
    "_HOSackOwnerReminder__onClick", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_canNavigate", 
    "_getEvents", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOSackOwnerReminder._HOSackOwnerReminder__onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminder"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOSackOwnerReminder._canNavigate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminder"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOSackOwnerReminder._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminder"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOSackOwnerReminder._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminder"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOSackOwnerReminder.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOSackOwnerReminder"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.notification.HOSackOwnerReminderListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "MSG_ID", 
    "_HOSackOwnerReminderListener__eventsCache", 
    "_HOSackOwnerReminderListener__hoController", 
    "_HOSackOwnerReminderListener__isSackOwnerAvailable", 
    "_HOSackOwnerReminderListener__tryNotify", 
    "_createDecorator", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners.BaseReminderListener"
  ]
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOSackOwnerReminderListener._HOSackOwnerReminderListener__isSackOwnerAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOSackOwnerReminderListener._HOSackOwnerReminderListener__tryNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOSackOwnerReminderListener._createDecorator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminderListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.HOSackOwnerReminderListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOSackOwnerReminderListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackOwnerReminderListener"
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.HOSackRareLoot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HOSackRareLoot__c11n", 
    "_HOSackRareLoot__getCustomizationItem", 
    "_HOSackRareLoot__getItemTypeID", 
    "_HOSackRareLoot__itemsCache", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOSackRareLoot._HOSackRareLoot__getCustomizationItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackRareLoot"
}

**Additional Topics:** Vehicle Customization, Hangar and Garage, Social Features and Communication

### holiday_ops.notification.HOSackRareLoot._HOSackRareLoot__getItemTypeID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackRareLoot"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOSackRareLoot._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackRareLoot"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOSackRareLoot._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.HOSackRareLoot"
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.HOSackRareLoot.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.HOSackRareLoot"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Social Features and Communication

### holiday_ops.notification.HolidayOpsGFNotificationTemplates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HO_ATTACHED_3D_REWARDS", 
    "HO_CHALLENGE_REWARDS", 
    "HO_MASTERY_REWARDS", 
    "HO_NEW_REWARD_KIT", 
    "HO_PIGGY_BANK_MULTIPLE_REWARDS", 
    "HO_PIGGY_BANK_ONE_REWARD", 
    "HO_QUEST_REWARDS", 
    "HO_RECEIVING_AWARDS", 
    "HO_RESOURCES_REMINDER", 
    "HO_SACKS_RARE_LOOT", 
    "HO_SACK_OWNER_MISSION_COMPLETED", 
    "HO_SACK_OWNER_REMINDER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.LootBoxConfigListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LootBoxConfigListener__itemsCache", 
    "_LootBoxConfigListener__lobbyContext", 
    "_LootBoxConfigListener__onServerSettingsChange", 
    "_LootBoxConfigListener__processSettings", 
    "start", 
    "stop"
  ], 
  "bases": [
    "notification.listeners._NotificationListener"
  ]
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.LootBoxConfigListener._LootBoxConfigListener__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.LootBoxConfigListener"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Events and Handlers, Social Features and Communication

### holiday_ops.notification.LootBoxConfigListener._LootBoxConfigListener__processSettings

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.LootBoxConfigListener"
}

**Additional Topics:** Resources and Configuration, Events and Handlers, Platform and System Integration, Social Features and Communication

### holiday_ops.notification.LootBoxConfigListener.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.LootBoxConfigListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.LootBoxConfigListener.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.LootBoxConfigListener"
}

**Additional Topics:** Events and Handlers, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.R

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

**Additional Topics:** XML and Game Configuration, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.SackOwnerMissionCompleted

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_SackOwnerMissionCompleted__friendController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_update", 
    "viewModel"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification"
  ]
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### holiday_ops.notification.SackOwnerMissionCompleted._update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.SackOwnerMissionCompleted"
}

**Additional Topics:** Missions and Objectives, Social Features and Communication

### holiday_ops.notification.SackOwnerMissionCompleted.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.SackOwnerMissionCompleted"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives, Social Features and Communication

### holiday_ops.notification.registerGamefaceNotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gamefaceNotifications)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.registerHONotifications

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Social Features and Communication

### holiday_ops.notification.registerNotificationsActionsHandlers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (handlersClasses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

### holiday_ops.notification.registerNotificationsListeners

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (listenerClasses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, Social Features and Communication

## Relationships

- holiday_ops.notification.HOFriendResourceReminderListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOFriendResourceReminderListener._HOFriendResourceReminderListener__friendStateChanged (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOFriendResourceReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOFriendResourceReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOFriendResourceReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOFriendResourceReminderListener.createCtx (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOFriendResourceReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.HOFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOFriendResourceReminderListener._HOFriendResourceReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankMultipleRewards - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_piggy_bank.HOPiggyBankSingleReward (Runtime class __bases__)
- holiday_ops.notification.HOPiggyBankMultipleRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOPiggyBankMultipleRewards._update (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankMultipleRewards - **DECLARES_PROPERTY** -> holiday_ops.notification.HOPiggyBankMultipleRewards.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOSackOwnerReminderListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.HOSackOwnerReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOSackOwnerReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOSackOwnerReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOSackOwnerReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOSackOwnerReminderListener._HOSackOwnerReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOSackOwnerReminderListener._HOSackOwnerReminderListener__isSackOwnerAvailable (Runtime class dictionary)
- holiday_ops.notification.SackOwnerMissionCompleted - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.notification.SackOwnerMissionCompleted - **DECLARES_METHOD** -> holiday_ops.notification.SackOwnerMissionCompleted._update (Runtime class dictionary)
- holiday_ops.notification.SackOwnerMissionCompleted - **DECLARES_PROPERTY** -> holiday_ops.notification.SackOwnerMissionCompleted.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOResourceReminderListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.HOResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOResourceReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.HOResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOResourceReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.HOResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOResourceReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.HOResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOResourceReminderListener.createCtx (Runtime class dictionary)
- holiday_ops.notification.HOResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOResourceReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.HOResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HOResourceReminderListener._HOResourceReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.HOMasteryRewards - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.notification.HOMasteryRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOMasteryRewards._update (Runtime class dictionary)
- holiday_ops.notification.HOMasteryRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOMasteryRewards._finalize (Runtime class dictionary)
- holiday_ops.notification.HOMasteryRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOMasteryRewards._onLoading (Runtime class dictionary)
- holiday_ops.notification.HOMasteryRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOMasteryRewards.createToolTip (Runtime class dictionary)
- holiday_ops.notification.HOMasteryRewards - **DECLARES_PROPERTY** -> holiday_ops.notification.HOMasteryRewards.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOMasteryRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOMasteryRewards._HOMasteryRewards__setRewards (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.notification.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.notification.HOReceivingAwards._update (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.notification.HOReceivingAwards._onLoading (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.notification.HOReceivingAwards._canNavigate (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.notification.HOReceivingAwards._HOReceivingAwards__getRewardsAwards (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards - **DECLARES_PROPERTY** -> holiday_ops.notification.HOReceivingAwards.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.notification.HOReceivingAwards.createToolTipContent (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.notification.HOReceivingAwards.createToolTip (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.notification.HOReceivingAwards._getEvents (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.notification.HOReceivingAwards._onClick (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.notification.HOReceivingAwards._HOReceivingAwards__processVehicleChange (Runtime class dictionary)
- holiday_ops.notification.HOReceivingAwards - **DECLARES_METHOD** -> holiday_ops.notification.HOReceivingAwards._HOReceivingAwards__setRewards (Runtime class dictionary)
- holiday_ops.notification.HolidayOpsGFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.HOAttached3DRewards - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.notification.HOAttached3DRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOAttached3DRewards._onLoading (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOAttached3DRewards.createToolTip (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards - **DECLARES_PROPERTY** -> holiday_ops.notification.HOAttached3DRewards.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOAttached3DRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOAttached3DRewards.createToolTipContent (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOAttached3DRewards._update (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__prepareRawData (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__setRewards (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOAttached3DRewards._getEvents (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__onGoToExterior (Runtime class dictionary)
- holiday_ops.notification.HOAttached3DRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOAttached3DRewards._HOAttached3DRewards__onGoToGarage (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminder - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.notification.HOSackOwnerReminder - **DECLARES_METHOD** -> holiday_ops.notification.HOSackOwnerReminder._HOSackOwnerReminder__onClick (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminder - **DECLARES_METHOD** -> holiday_ops.notification.HOSackOwnerReminder._update (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminder - **DECLARES_METHOD** -> holiday_ops.notification.HOSackOwnerReminder._canNavigate (Runtime class dictionary)
- holiday_ops.notification.HOSackOwnerReminder - **DECLARES_PROPERTY** -> holiday_ops.notification.HOSackOwnerReminder.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOSackOwnerReminder - **DECLARES_METHOD** -> holiday_ops.notification.HOSackOwnerReminder._getEvents (Runtime class dictionary)
- holiday_ops.notification.HOChallengeRewards - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.notification.HOChallengeRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOChallengeRewards._update (Runtime class dictionary)
- holiday_ops.notification.HOChallengeRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOChallengeRewards._onLoading (Runtime class dictionary)
- holiday_ops.notification.HOChallengeRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOChallengeRewards.createToolTip (Runtime class dictionary)
- holiday_ops.notification.HOChallengeRewards - **DECLARES_PROPERTY** -> holiday_ops.notification.HOChallengeRewards.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOChallengeRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOChallengeRewards.createToolTipContent (Runtime class dictionary)
- holiday_ops.notification.HOChallengeRewards - **DECLARES_METHOD** -> holiday_ops.notification.HOChallengeRewards._HOChallengeRewards__setRewards (Runtime class dictionary)
- holiday_ops.notification.HOSackRareLoot - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.notification.HOSackRareLoot - **DECLARES_METHOD** -> holiday_ops.notification.HOSackRareLoot._update (Runtime class dictionary)
- holiday_ops.notification.HOSackRareLoot - **DECLARES_METHOD** -> holiday_ops.notification.HOSackRareLoot._finalize (Runtime class dictionary)
- holiday_ops.notification.HOSackRareLoot - **DECLARES_PROPERTY** -> holiday_ops.notification.HOSackRareLoot.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOSackRareLoot - **DECLARES_METHOD** -> holiday_ops.notification.HOSackRareLoot._HOSackRareLoot__getCustomizationItem (Runtime class dictionary)
- holiday_ops.notification.HOSackRareLoot - **DECLARES_METHOD** -> holiday_ops.notification.HOSackRareLoot._HOSackRareLoot__getItemTypeID (Runtime class dictionary)
- holiday_ops.notification.HOGiftMachineAvailableHandler - **INHERITS** -> notification.actions_handlers.ActionHandler (Runtime class __bases__)
- holiday_ops.notification.HOGiftMachineAvailableHandler - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.notification.HOGiftMachineAvailableHandler - **DECLARES_METHOD** -> holiday_ops.notification.HOGiftMachineAvailableHandler.getActions (Runtime class dictionary)
- holiday_ops.notification.HOGiftMachineAvailableHandler - **DECLARES_METHOD** -> holiday_ops.notification.HOGiftMachineAvailableHandler.handleAction (Runtime class dictionary)
- holiday_ops.notification.HOGiftMachineAvailableHandler - **DECLARES_METHOD** -> holiday_ops.notification.HOGiftMachineAvailableHandler.getNotType (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.notification.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.notification.HOPiggyBankSingleReward._update (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.notification.HOPiggyBankSingleReward._onLoading (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.notification.HOPiggyBankSingleReward._canNavigate (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.notification.HOPiggyBankSingleReward.createToolTip (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward - **DECLARES_PROPERTY** -> holiday_ops.notification.HOPiggyBankSingleReward.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.notification.HOPiggyBankSingleReward._hasBonusStyle (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.notification.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onStylePreview (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.notification.HOPiggyBankSingleReward._getEvents (Runtime class dictionary)
- holiday_ops.notification.HOPiggyBankSingleReward - **DECLARES_METHOD** -> holiday_ops.notification.HOPiggyBankSingleReward._HOPiggyBankSingleReward__onGoToFriends (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableHandler - **INHERITS** -> notification.actions_handlers.NavigationDisabledActionHandler (Runtime class __bases__)
- holiday_ops.notification.HOMarketplaceAvailableHandler - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.notification.HOMarketplaceAvailableHandler - **DECLARES_METHOD** -> holiday_ops.notification.HOMarketplaceAvailableHandler.getActions (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableHandler - **DECLARES_METHOD** -> holiday_ops.notification.HOMarketplaceAvailableHandler.handleAction (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableHandler - **DECLARES_METHOD** -> holiday_ops.notification.HOMarketplaceAvailableHandler.getNotType (Runtime class dictionary)
- holiday_ops.notification - **IMPORTS** -> holiday_ops.notification.actions_handlers (Runtime module namespace reference)
- holiday_ops.notification.LootBoxConfigListener - **INHERITS** -> notification.listeners._NotificationListener (Runtime class __bases__)
- holiday_ops.notification.LootBoxConfigListener - **DECLARES_METHOD** -> holiday_ops.notification.LootBoxConfigListener.stop (Runtime class dictionary)
- holiday_ops.notification.LootBoxConfigListener - **DECLARES_METHOD** -> holiday_ops.notification.LootBoxConfigListener.start (Runtime class dictionary)
- holiday_ops.notification.LootBoxConfigListener - **DECLARES_METHOD** -> holiday_ops.notification.LootBoxConfigListener._LootBoxConfigListener__onServerSettingsChange (Runtime class dictionary)
- holiday_ops.notification.LootBoxConfigListener - **DECLARES_METHOD** -> holiday_ops.notification.LootBoxConfigListener._LootBoxConfigListener__processSettings (Runtime class dictionary)
- holiday_ops.notification.HOResourcesReminder - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.notification.HOResourcesReminder - **DECLARES_METHOD** -> holiday_ops.notification.HOResourcesReminder._update (Runtime class dictionary)
- holiday_ops.notification.HOResourcesReminder - **DECLARES_METHOD** -> holiday_ops.notification.HOResourcesReminder._HOResourcesReminder__enterFriendHangar (Runtime class dictionary)
- holiday_ops.notification.HOResourcesReminder - **DECLARES_METHOD** -> holiday_ops.notification.HOResourcesReminder._canNavigate (Runtime class dictionary)
- holiday_ops.notification.HOResourcesReminder - **DECLARES_PROPERTY** -> holiday_ops.notification.HOResourcesReminder.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOResourcesReminder - **DECLARES_METHOD** -> holiday_ops.notification.HOResourcesReminder._HOResourcesReminder__onClick (Runtime class dictionary)
- holiday_ops.notification.HOResourcesReminder - **DECLARES_METHOD** -> holiday_ops.notification.HOResourcesReminder._navigateToNy (Runtime class dictionary)
- holiday_ops.notification.HOResourcesReminder - **DECLARES_METHOD** -> holiday_ops.notification.HOResourcesReminder._getEvents (Runtime class dictionary)
- holiday_ops.notification.HONewRewardKit - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.ho_notification.HONotification (Runtime class __bases__)
- holiday_ops.notification.HONewRewardKit - **DECLARES_METHOD** -> holiday_ops.notification.HONewRewardKit._update (Runtime class dictionary)
- holiday_ops.notification.HONewRewardKit - **DECLARES_METHOD** -> holiday_ops.notification.HONewRewardKit._canNavigate (Runtime class dictionary)
- holiday_ops.notification.HONewRewardKit - **DECLARES_PROPERTY** -> holiday_ops.notification.HONewRewardKit.viewModel (Runtime property descriptor)
- holiday_ops.notification.HONewRewardKit - **DECLARES_METHOD** -> holiday_ops.notification.HONewRewardKit._getEvents (Runtime class dictionary)
- holiday_ops.notification.HONewRewardKit - **DECLARES_METHOD** -> holiday_ops.notification.HONewRewardKit._HONewRewardKit__onClick (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HONoFriendResourceReminderListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HONoFriendResourceReminderListener.stop (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HONoFriendResourceReminderListener.start (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HONoFriendResourceReminderListener.createCtx (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HONoFriendResourceReminderListener._createNotificationData (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__onSwitchView (Runtime class dictionary)
- holiday_ops.notification.HONoFriendResourceReminderListener - **DECLARES_METHOD** -> holiday_ops.notification.HONoFriendResourceReminderListener._HONoFriendResourceReminderListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.HOQuestReward - **INHERITS** -> holiday_ops.gui.impl.lobby.gf_notifications.award_notification_base.AwardNotificationBase (Runtime class __bases__)
- holiday_ops.notification.HOQuestReward - **DECLARES_METHOD** -> holiday_ops.notification.HOQuestReward._update (Runtime class dictionary)
- holiday_ops.notification.HOQuestReward - **DECLARES_METHOD** -> holiday_ops.notification.HOQuestReward._onLoading (Runtime class dictionary)
- holiday_ops.notification.HOQuestReward - **DECLARES_METHOD** -> holiday_ops.notification.HOQuestReward.createToolTip (Runtime class dictionary)
- holiday_ops.notification.HOQuestReward - **DECLARES_PROPERTY** -> holiday_ops.notification.HOQuestReward.viewModel (Runtime property descriptor)
- holiday_ops.notification.HOQuestReward - **DECLARES_METHOD** -> holiday_ops.notification.HOQuestReward.createToolTipContent (Runtime class dictionary)
- holiday_ops.notification.HOQuestReward - **DECLARES_METHOD** -> holiday_ops.notification.HOQuestReward._HOQuestReward__setRewards (Runtime class dictionary)
- holiday_ops.notification - **IMPORTS** -> holiday_ops.notification.decorators (Runtime module namespace reference)
- holiday_ops.notification - **IMPORTS** -> holiday_ops.notification.listeners (Runtime module namespace reference)
- holiday_ops.notification.HOMarketplaceAvailableListener - **INHERITS** -> notification.listeners.BaseReminderListener (Runtime class __bases__)
- holiday_ops.notification.HOMarketplaceAvailableListener - **DECLARES_METHOD** -> holiday_ops.notification.HOMarketplaceAvailableListener._createDecorator (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableListener - **DECLARES_METHOD** -> holiday_ops.notification.HOMarketplaceAvailableListener.stop (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableListener - **DECLARES_METHOD** -> holiday_ops.notification.HOMarketplaceAvailableListener.start (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableListener - **DECLARES_METHOD** -> holiday_ops.notification.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__tryNotify (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableListener - **DECLARES_METHOD** -> holiday_ops.notification.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__onTokensUpdated (Runtime class dictionary)
- holiday_ops.notification.HOMarketplaceAvailableListener - **DECLARES_METHOD** -> holiday_ops.notification.HOMarketplaceAvailableListener._HOMarketplaceAvailableListener__isMarketplaceAvailable (Runtime class dictionary)