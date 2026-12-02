# one_time_gift.gui.shared.event_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/one_time_gift.gui.shared.event_dispatcher
- **Objects:** 97
- **Updated:** 2026-12-02 11:22:15

## Objects

### one_time_gift.gui.shared.event_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

one_time_gift/scripts/client/one_time_gift/gui/shared/event_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "AsyncReturn", 
    "BranchListType", 
    "EventNotificationCommand", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "IOneTimeGiftController", 
    "NotificationEvent", 
    "R", 
    "WindowNotificationCommand", 
    "_logger", 
    "_switchOrLoadOneTimeGiftView", 
    "absolute_import", 
    "canEnterOneTimeGift", 
    "closeOneTimeGiftWindow", 
    "dependency", 
    "getOneTimeGiftView", 
    "logging", 
    "processWDRCompensation", 
    "showBranchSelectionWindow", 
    "showCollectorsCompensationWindow", 
    "showConfirmSelectionDialog", 
    "showFullAdditionalRewardWindow", 
    "showFullBranchRewardWindow", 
    "showIntroWindow", 
    "showNewbieAdditionalRewardWindow", 
    "showNewbieBranchRewardWindow", 
    "showWDRBranchRewardWindow", 
    "showWDRBranchSelectionWindow", 
    "showWDRCompensationWindow", 
    "tryEnterOneTimeGift", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.BranchListType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL", 
    "NEWBIE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.BranchListType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.BranchListType"
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_EventNotificationCommand__event", 
    "execute", 
    "fini", 
    "getEvent", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.getEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Resources and Configuration

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Localization and Text

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Logging and Diagnostics

### one_time_gift.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Events and Handlers, Platform and System Integration

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "activeQueueLength", 
    "append", 
    "clear", 
    "hasLock", 
    "hasWindow", 
    "isEnabled", 
    "isExecuting", 
    "lock", 
    "postponeActive", 
    "postponedCount", 
    "releasePostponed", 
    "unlock"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Matchmaker and Matchmaking

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "canReceiveBaseOTGRewards", 
    "canReceiveWDRRewards", 
    "enterOTGStateMachine", 
    "getAvailabilityError", 
    "getBranchById", 
    "getBranchesSortedForNation", 
    "getConfig", 
    "getEndTime", 
    "getHoStartTime", 
    "getNotificationReminderTimerStart", 
    "getNotificationTriggerStart", 
    "getRemindBattlesAmount", 
    "getStartTime", 
    "getWDRShopCoins", 
    "introShown", 
    "isActive", 
    "isAdditionalRewardReceived", 
    "isBattlesReminderPending", 
    "isBranchListPurchased", 
    "isCollectorsCompensationReceived", 
    "isEnabled", 
    "isEntryPointActive", 
    "isEntryPointEnabled", 
    "isFullListBranchReceived", 
    "isLoginPopupHandled", 
    "isNewbieBranchReceived", 
    "isPlayerNewbie", 
    "isSimplifiedOtg", 
    "isWDRBranchCompensationReceived", 
    "isWDRBranchReceived", 
    "onBattleResultsCountIncrease", 
    "onEntryPointClicked", 
    "onEntryPointUpdated", 
    "onPlayerOTGStatusChanged", 
    "onRewardNotificationUpdate", 
    "onSettingsChanged", 
    "onShowInfoClicked", 
    "onViewError"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.canReceiveBaseOTGRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.canReceiveWDRRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.enterOTGStateMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getAvailabilityError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getBranchById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchId, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getBranchesSortedForNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getHoStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getNotificationReminderTimerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getNotificationTriggerStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getRemindBattlesAmount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getWDRShopCoins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.introShown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isAdditionalRewardReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isBattlesReminderPending

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isBranchListPurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branchListType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isCollectorsCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isEntryPointActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isEntryPointEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isFullListBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isLoginPopupHandled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isNewbieBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isPlayerNewbie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isSimplifiedOtg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isWDRBranchCompensationReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isWDRBranchReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.onEntryPointClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.onShowInfoClicked

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.onViewError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers

### one_time_gift.gui.shared.event_dispatcher.NotificationEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_args", 
    "_kwargs", 
    "_method", 
    "isEventSet"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.NotificationEvent.isEventSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.NotificationEvent"
}

**Additional Topics:** Events and Handlers, User Interface, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.R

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

**Additional Topics:** XML and Game Configuration, Events and Handlers, User Interface, Resources and Configuration

### one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_WindowNotificationCommand__window", 
    "execute", 
    "fini", 
    "getWindow", 
    "init"
  ], 
  "bases": [
    "gui.impl.pub.notification_commands.NotificationCommand"
  ]
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Social Features and Communication

### one_time_gift.gui.shared.event_dispatcher._logger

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

**Additional Topics:** Events and Handlers, User Interface, Logging and Diagnostics

### one_time_gift.gui.shared.event_dispatcher._switchOrLoadOneTimeGiftView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### one_time_gift.gui.shared.event_dispatcher.canEnterOneTimeGift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.closeOneTimeGiftWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### one_time_gift.gui.shared.event_dispatcher.getOneTimeGiftView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### one_time_gift.gui.shared.event_dispatcher.processWDRCompensation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Platform and System Integration

### one_time_gift.gui.shared.event_dispatcher.showBranchSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### one_time_gift.gui.shared.event_dispatcher.showCollectorsCompensationWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### one_time_gift.gui.shared.event_dispatcher.showConfirmSelectionDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### one_time_gift.gui.shared.event_dispatcher.showFullAdditionalRewardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### one_time_gift.gui.shared.event_dispatcher.showFullBranchRewardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### one_time_gift.gui.shared.event_dispatcher.showIntroWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (onConfirmCallback=, onCloseCallback=, onErrorCallback=, showAnimation=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### one_time_gift.gui.shared.event_dispatcher.showNewbieAdditionalRewardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### one_time_gift.gui.shared.event_dispatcher.showNewbieBranchRewardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### one_time_gift.gui.shared.event_dispatcher.showWDRBranchRewardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### one_time_gift.gui.shared.event_dispatcher.showWDRBranchSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (onConfirmCallback=, onCloseCallback=, onErrorCallback=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### one_time_gift.gui.shared.event_dispatcher.showWDRCompensationWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rewards=, onCloseCallback=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### one_time_gift.gui.shared.event_dispatcher.tryEnterOneTimeGift

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### one_time_gift.gui.shared.event_dispatcher.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- one_time_gift.gui.shared.event_dispatcher.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.NotificationEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.NotificationEvent - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.NotificationEvent.isEventSet (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher - **IMPORTS** -> logging (Runtime module namespace reference)
- one_time_gift.gui.shared.event_dispatcher.BranchListType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.BranchListType - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.BranchListType._member_type_ (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.execute (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.init (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.getEvent (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.fini (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.EventNotificationCommand.getWindow (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isBattlesReminderPending (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.introShown (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.enterOTGStateMachine (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.onShowInfoClicked (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isBranchListPurchased (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getNotificationReminderTimerStart (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isEntryPointActive (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getEndTime (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isNewbieBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getStartTime (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getNotificationTriggerStart (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getBranchesSortedForNation (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.onViewError (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.canReceiveWDRRewards (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isLoginPopupHandled (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isWDRBranchCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getRemindBattlesAmount (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getHoStartTime (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isAdditionalRewardReceived (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getWDRShopCoins (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isWDRBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isFullListBranchReceived (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isActive (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getBranchById (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.canReceiveBaseOTGRewards (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isSimplifiedOtg (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.onEntryPointClicked (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isCollectorsCompensationReceived (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getAvailabilityError (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isPlayerNewbie (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.isEntryPointEnabled (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IOneTimeGiftController.getConfig (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher - **IMPORTS** -> typing (Runtime module namespace reference)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- one_time_gift.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> one_time_gift.gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)