# grinch_progression.gui.shared.event_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch_progression.gui.shared.event_dispatcher
- **Objects:** 70
- **Updated:** 2026-12-02 11:00:38

## Objects

### grinch_progression.gui.shared.event_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch_progression/scripts/client/grinch_progression/gui/shared/event_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "IGrinchProgressionController", 
    "IGuiLoader", 
    "INotificationWindowController", 
    "R", 
    "SystemMessages", 
    "UseFading", 
    "WindowNotificationCommand", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus", 
    "g_prbLoader", 
    "isHangarLoaded", 
    "isViewLoaded", 
    "showAboutGameBoard", 
    "showAttachmentRewardWindow", 
    "showGameBoardProgressionInfoView", 
    "showGameBoardView", 
    "showGrinchResultsView", 
    "showHangar", 
    "showIntoVideoWindow"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy, Resources and Configuration

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "enoughForClaimReward", 
    "getChapterDates", 
    "getClaimableRewardsSeenCount", 
    "getConfig", 
    "getCurrentChapter", 
    "getCurrentSeasonChapters", 
    "getEndEventDate", 
    "getFinalStepPrice", 
    "getGrinchVehicles", 
    "getIsFirstEntry", 
    "getMaxChapterStep", 
    "getNextChapter", 
    "getPoints", 
    "getPointsSeenCount", 
    "getPreviousPointsCount", 
    "getProgressionState", 
    "getStartEventDate", 
    "getTimeTillSeasonStart", 
    "getUserProgression", 
    "isEnabled", 
    "isStepClaimed", 
    "onDataUpdated", 
    "setClaimableRewardsSeenCount", 
    "setIsFirstEntry", 
    "setPointsSeenCount", 
    "setPreviousPointsCount", 
    "token"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.enoughForClaimReward

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Events and Handlers, User Interface

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getChapterDates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Events and Handlers, User Interface

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getCurrentChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getCurrentSeasonChapters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getEndEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getFinalStepPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getGrinchVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getMaxChapterStep

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getNextChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getProgressionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getStartEventDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getTimeTillSeasonStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getUserProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.isStepClaimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, stepId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setClaimableRewardsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Progression and Economy, Entities and Components, Events and Handlers, User Interface

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setIsFirstEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setPointsSeenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setPreviousPointsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.token

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader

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

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Localization and Text

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Events and Handlers, User Interface, Logging and Diagnostics

### grinch_progression.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Events and Handlers, Platform and System Integration

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController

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

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Matchmaker and Matchmaking

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.R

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

**Additional Topics:** XML and Game Configuration, Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.UseFading

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_callback", 
    "_currentFunctions", 
    "_fadeManager", 
    "_hide", 
    "_layer", 
    "_show", 
    "_waitForLayoutReady"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand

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

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Social Features and Communication

### grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Social Features and Communication

### grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Social Features and Communication

### grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Social Features and Communication

### grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Social Features and Communication

### grinch_progression.gui.shared.event_dispatcher.isHangarLoaded

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.isViewLoaded

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (layoutID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.showAboutGameBoard

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.showAttachmentRewardWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (element, isFirstEntry)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Events and Handlers

### grinch_progression.gui.shared.event_dispatcher.showGameBoardProgressionInfoView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.showGameBoardView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.showGrinchResultsView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage, Progression and Economy

### grinch_progression.gui.shared.event_dispatcher.showIntoVideoWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

## Relationships

- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getNextChapter (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getChapterDates (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getCurrentChapter (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.isEnabled (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setClaimableRewardsSeenCount (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getCurrentSeasonChapters (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getTimeTillSeasonStart (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setIsFirstEntry (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getUserProgression (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.enoughForClaimReward (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getStartEventDate (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getPoints (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getEndEventDate (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.setPointsSeenCount (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getPreviousPointsCount (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.isStepClaimed (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.token (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getConfig (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getGrinchVehicles (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getProgressionState (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getFinalStepPrice (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGrinchProgressionController.getMaxChapterStep (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- grinch_progression.gui.shared.event_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.UseFading - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> grinch_progression.gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)
- grinch_progression.gui.shared.event_dispatcher - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- grinch_progression.gui.shared.event_dispatcher - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)