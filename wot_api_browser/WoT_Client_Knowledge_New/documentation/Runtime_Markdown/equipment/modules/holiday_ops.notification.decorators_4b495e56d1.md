# holiday_ops.notification.decorators

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.notification.decorators
- **Objects:** 123
- **Updated:** 2026-12-02 11:19:50

## Objects

### holiday_ops.notification.decorators

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/notification/decorators.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "HOFriendResourceCollectingAvailableDecorator", 
    "HOFriendResourceReminderDecorator", 
    "HOMarketplaceAvailableDecorator", 
    "HOMessageButtonDecorator", 
    "HONoFriendsReminderDecorator", 
    "HOResourceReminderDecorator", 
    "HOSackOwnerReminderDecorator", 
    "HolidayOpsGFNotificationTemplates", 
    "IGlobalListener", 
    "IHolidayOpsController", 
    "MessageDecorator", 
    "NOTIFICATION_BUTTON_STATE", 
    "NOTIFICATION_TYPE", 
    "NotificationGroup", 
    "NotificationGuiSettings", 
    "NotificationPriorityLevel", 
    "R", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_settings", 
    "getCache", 
    "makeTooltip", 
    "uuid"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

**Additional Topics:** Social Features and Communication, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOFriendResourceReminderDecorator__makeEntity", 
    "_HOFriendResourceReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

**Additional Topics:** Social Features and Communication, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceReminderDecorator"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components, Python API and Object Model

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceReminderDecorator"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Python API and Object Model, XML and Game Configuration

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceReminderDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.decorators.HOFriendResourceReminderDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOFriendResourceReminderDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOMarketplaceAvailableDecorator__makeEntity", 
    "_HOMarketplaceAvailableDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMessageButtonDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_HOMessageButtonDecorator__doUpdateButtons", 
    "_HOMessageButtonDecorator__updateButtonsOnQueueChanged", 
    "_getButtonState", 
    "_hoController", 
    "_isButtonEnabled", 
    "_make", 
    "_updateButtons", 
    "_updateEntityButtons", 
    "clear", 
    "onDequeued", 
    "onEnqueued", 
    "onUnitFlagsChanged"
  ], 
  "bases": [
    "notification.decorators.MessageDecorator", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMessageButtonDecorator._HOMessageButtonDecorator__doUpdateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMessageButtonDecorator._HOMessageButtonDecorator__updateButtonsOnQueueChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

**Additional Topics:** Matchmaker and Matchmaking, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMessageButtonDecorator._getButtonState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMessageButtonDecorator._isButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMessageButtonDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMessageButtonDecorator._updateButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMessageButtonDecorator._updateEntityButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMessageButtonDecorator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMessageButtonDecorator.onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

**Additional Topics:** Matchmaker and Matchmaking, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMessageButtonDecorator.onEnqueued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, queueType, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

**Additional Topics:** Matchmaker and Matchmaking, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOMessageButtonDecorator.onUnitFlagsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flags, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOMessageButtonDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HONoFriendsReminderDecorator__makeEntity", 
    "_HONoFriendsReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HONoFriendsReminderDecorator"
}

**Additional Topics:** Social Features and Communication, BigWorld Engine, Entities and Components, Python API and Object Model

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HONoFriendsReminderDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model, Resources and Configuration, XML and Game Configuration

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HONoFriendsReminderDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### holiday_ops.notification.decorators.HONoFriendsReminderDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HONoFriendsReminderDecorator"
}

**Additional Topics:** Social Features and Communication, Python API and Object Model

### holiday_ops.notification.decorators.HOResourceReminderDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOResourceReminderDecorator__makeEntity", 
    "_HOResourceReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.decorators.HOResourceReminderDecorator._HOResourceReminderDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOResourceReminderDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.decorators.HOResourceReminderDecorator._HOResourceReminderDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOResourceReminderDecorator"
}

**Additional Topics:** Resources and Configuration, Python API and Object Model, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.decorators.HOResourceReminderDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOResourceReminderDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.decorators.HOResourceReminderDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOResourceReminderDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_HOSackOwnerReminderDecorator__makeEntity", 
    "_HOSackOwnerReminderDecorator__makeSettings", 
    "getGroup", 
    "getType"
  ], 
  "bases": [
    "holiday_ops.notification.decorators.HOMessageButtonDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOSackOwnerReminderDecorator"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOSackOwnerReminderDecorator"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOSackOwnerReminderDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HOSackOwnerReminderDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.HOSackOwnerReminderDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.HolidayOpsGFNotificationTemplates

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

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Python API and Object Model

### holiday_ops.notification.decorators.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IGlobalListener"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Events and Handlers, Python API and Object Model

### holiday_ops.notification.decorators.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IGlobalListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IGlobalListener"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController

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

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage, Python API and Object Model

### holiday_ops.notification.decorators.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Maps and Environment, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, Python API and Object Model

### holiday_ops.notification.decorators.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives, Python API and Object Model

### holiday_ops.notification.decorators.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Python API and Object Model, Resources and Configuration

### holiday_ops.notification.decorators.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage, Python API and Object Model

### holiday_ops.notification.decorators.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Social Features and Communication, Entities and Components, Python API and Object Model

### holiday_ops.notification.decorators.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface, Python API and Object Model

### holiday_ops.notification.decorators.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.notification.decorators.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.MessageDecorator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_make", 
    "getGroup", 
    "getOrder", 
    "getSavedData", 
    "getType", 
    "update"
  ], 
  "bases": [
    "notification.decorators._NotificationDecorator"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.MessageDecorator._make

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.MessageDecorator.getGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.MessageDecorator.getOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.MessageDecorator.getSavedData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.MessageDecorator.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.MessageDecorator.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.MessageDecorator"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.NOTIFICATION_BUTTON_STATE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEFAULT", 
    "ENABLED", 
    "HIDDEN", 
    "VISIBLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.NOTIFICATION_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "ADVENT_CALENDAR_DOORS_AVAILABLE", 
    "AUCTION_STAGE_FINISH", 
    "AUCTION_STAGE_START", 
    "BATTLE_MATTERS_TASK_REMINDER", 
    "BATTLE_PASS_SWITCH_CHAPTER_REMINDER", 
    "CHALLENGES_REMINDER", 
    "CHALLENGES_START", 
    "CLAN_APP", 
    "CLAN_APPS", 
    "CLAN_APP_ACTION", 
    "CLAN_INVITE", 
    "CLAN_INVITES", 
    "CLAN_INVITE_ACTION", 
    "COLLECTIONS_ENTRY", 
    "COLLECTIONS_RENEW", 
    "COMP7_OFFER_TOKENS", 
    "EMAIL_CONFIRMATION_REMINDER", 
    "EXCHANGE_RATE_GOLD_DISCOUNT", 
    "EXCHANGE_RATE_XP_DISCOUNT", 
    "FREE_XP_VEHICLE_OBTAINED", 
    "FRIENDSHIP_RQ", 
    "HO_FRIEND_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_FRIEND_RESOURCE_REMINDER", 
    "HO_MARKETPLACE_AVAILABLE", 
    "HO_NO_FRIENDS_REMINDER", 
    "HO_RESOURCE_REMINDER", 
    "HO_SACK_OWNER_REMINDER", 
    "INVITE", 
    "MESSAGE", 
    "MISSING_EVENTS", 
    "OPEN_BUNDLE_ENTRY", 
    "OTG_REWARD_AVAILABLE", 
    "PRESTIGE_FIRST_ENTRY", 
    "PROGRESSIVE_REWARD", 
    "RANGE", 
    "RECRUIT_REMINDER", 
    "RESOURCE_WELL_START", 
    "SENIORITY_AWARDS_QUEST", 
    "SENIORITY_AWARDS_TOKENS", 
    "SENIORITY_AWARDS_VEHICLE_SELECTION", 
    "UNDEFINED", 
    "VEH_SKILL_TREE_PERK_AVAILABLE", 
    "WGNC_POP_UP", 
    "WINBACK_SELECTABLE_REWARD_AVAILABLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.NotificationGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ALL", 
    "INFO", 
    "INVITE", 
    "OFFER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.NotificationGuiSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_NotificationGuiSettings__customEvent", 
    "_NotificationGuiSettings__validate", 
    "auxData", 
    "decorator", 
    "getCustomEvent", 
    "groupID", 
    "isAlert", 
    "isNotify", 
    "lifeTime", 
    "messageSubtype", 
    "messageType", 
    "onlyNCList", 
    "onlyPopUp", 
    "priorityLevel", 
    "setCustomEvent", 
    "showAt"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Social Features and Communication, XML and Game Configuration

### holiday_ops.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Python API and Object Model, Resources and Configuration, Security and Validation, Social Features and Communication

### holiday_ops.notification.decorators.NotificationGuiSettings.getCustomEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.decorators.NotificationGuiSettings.setCustomEvent

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.NotificationGuiSettings"
}

**Additional Topics:** Events and Handlers, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.decorators.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.notification.decorators.NotificationPriorityLevel"
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.R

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

**Additional Topics:** XML and Game Configuration, Python API and Object Model, Resources and Configuration, Social Features and Communication

### holiday_ops.notification.decorators.getCache

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

### holiday_ops.notification.decorators.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Python API and Object Model, Social Features and Communication

## Relationships

- holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator - **INHERITS** -> holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOFriendResourceCollectingAvailableDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.NotificationGroup - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator - **INHERITS** -> holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HONoFriendsReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HONoFriendsReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HONoFriendsReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HONoFriendsReminderDecorator._HONoFriendsReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator - **INHERITS** -> holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOFriendResourceReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOFriendResourceReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HOFriendResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOFriendResourceReminderDecorator._HOFriendResourceReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **INHERITS** -> notification.decorators.MessageDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMessageButtonDecorator._updateButtons (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMessageButtonDecorator._make (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMessageButtonDecorator.clear (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMessageButtonDecorator._HOMessageButtonDecorator__updateButtonsOnQueueChanged (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMessageButtonDecorator._updateEntityButtons (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMessageButtonDecorator._HOMessageButtonDecorator__doUpdateButtons (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMessageButtonDecorator._isButtonEnabled (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMessageButtonDecorator.onEnqueued (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMessageButtonDecorator.onUnitFlagsChanged (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMessageButtonDecorator._getButtonState (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMessageButtonDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMessageButtonDecorator.onDequeued (Runtime class dictionary)
- holiday_ops.notification.decorators.NotificationGuiSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> holiday_ops.notification.decorators.NotificationGuiSettings.setCustomEvent (Runtime class dictionary)
- holiday_ops.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> holiday_ops.notification.decorators.NotificationGuiSettings.getCustomEvent (Runtime class dictionary)
- holiday_ops.notification.decorators.NotificationGuiSettings - **DECLARES_METHOD** -> holiday_ops.notification.decorators.NotificationGuiSettings._NotificationGuiSettings__validate (Runtime class dictionary)
- holiday_ops.notification.decorators - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.notification.decorators.HolidayOpsGFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- holiday_ops.notification.decorators.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IGlobalListener.startGlobalListening (Runtime class dictionary)
- holiday_ops.notification.decorators.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- holiday_ops.notification.decorators.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- holiday_ops.notification.decorators.IGlobalListener - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- holiday_ops.notification.decorators.HOResourceReminderDecorator - **INHERITS** -> holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOResourceReminderDecorator._HOResourceReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOResourceReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOResourceReminderDecorator._HOResourceReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HOResourceReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOResourceReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.NOTIFICATION_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator - **INHERITS** -> holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOSackOwnerReminderDecorator._HOSackOwnerReminderDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOSackOwnerReminderDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOSackOwnerReminderDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOSackOwnerReminderDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators - **IMPORTS** -> uuid (Runtime module namespace reference)
- holiday_ops.notification.decorators.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.decorators.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.decorators.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.decorators.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.decorators.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.decorators.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.decorators.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.notification.decorators.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.notification.decorators.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.notification.decorators.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.notification.decorators - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.notification.decorators.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.notification.decorators.NotificationPriorityLevel - **DECLARES_METHOD** -> holiday_ops.notification.decorators.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator - **INHERITS** -> notification.decorators._NotificationDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.MessageDecorator._make (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.MessageDecorator.getSavedData (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.MessageDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.MessageDecorator.update (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.MessageDecorator.getOrder (Runtime class dictionary)
- holiday_ops.notification.decorators.MessageDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.MessageDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator - **INHERITS** -> holiday_ops.notification.decorators.HOMessageButtonDecorator (Runtime class __bases__)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeEntity (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator._HOMarketplaceAvailableDecorator__makeSettings (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator.getType (Runtime class dictionary)
- holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator - **DECLARES_METHOD** -> holiday_ops.notification.decorators.HOMarketplaceAvailableDecorator.getGroup (Runtime class dictionary)
- holiday_ops.notification.decorators.NOTIFICATION_BUTTON_STATE - **INHERITS** -> __builtin__.object (Runtime class __bases__)