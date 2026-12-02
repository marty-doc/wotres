# holiday_ops.gui.shared.event_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.shared.event_dispatcher
- **Objects:** 141
- **Updated:** 2026-12-02 11:19:40

## Objects

### holiday_ops.gui.shared.event_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/shared/event_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 46, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "HolidayOpsGFNotificationTemplates", 
    "IFriendServiceController", 
    "IGuiLoader", 
    "IHolidayOpsController", 
    "INotificationWindowController", 
    "R", 
    "ViewStatus", 
    "WindowFlags", 
    "WindowLayer", 
    "WindowNotificationCommand", 
    "absolute_import", 
    "dependency", 
    "events", 
    "findAndLoadWindow", 
    "g_eventBus", 
    "pushGFNotification", 
    "pushHOAttached3DRewardsMessage", 
    "pushHOChallengeRewardsMessage", 
    "pushHOLevelUpMessage", 
    "pushHOMasteryRewardsMessage", 
    "pushHOPiggyBankMultipleRewardsMessage", 
    "pushHOPiggyBankSingleRewardMessage", 
    "pushHOQuestRewardsMessage", 
    "pushHOSackOwnerMissionCompletedMessage", 
    "pushHOSacksRareLootMessage", 
    "showAboutEvent", 
    "showBundlePurchaseDialog", 
    "showCelebrityAnimationWindow", 
    "showCelebrityStories", 
    "showGiftMachineTokenPurchaseDialog", 
    "showHOGiftMachineLootListView", 
    "showHOHangarNameSelectionWindow", 
    "showHOInfoViewWindow", 
    "showHOLevelUpWindow", 
    "showHOMasteryProgressioDialog", 
    "showHOPetRewardWindow", 
    "showHOResourcesIntro", 
    "showHolidayOpsMainView", 
    "showSurpriseGiftWindow"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.GUI_SETTINGS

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.shared.event_dispatcher.HolidayOpsGFNotificationTemplates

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.addBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.bestFriendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.collectFriendResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.deleteBestFriend

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.enterFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.friendHangarSpaId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.friendList

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.getBestFriendsResourceData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.getFriendCollectingCooldownTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.getFriendName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.getFriendState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.getFriendTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.hasBeenUpdatedOnce

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.isFriendOnline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.isInFriendHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.isServiceEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.leaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.maxBestFriendsCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.preLeaveFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.updateFriendList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IFriendServiceController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IGuiLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Resources and Configuration

### holiday_ops.gui.shared.event_dispatcher.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Localization and Text

### holiday_ops.gui.shared.event_dispatcher.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Logging and Diagnostics

### holiday_ops.gui.shared.event_dispatcher.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Platform and System Integration

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Maps and Environment

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Battle Interface and HUD

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Matchmaker and Matchmaking

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.append

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, command)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.hasLock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.hasWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.isExecuting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.postponeActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.postponedCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.INotificationWindowController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, Resources and Configuration

### holiday_ops.gui.shared.event_dispatcher.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.findAndLoadWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (useQueue, windowType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.pushGFNotification

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Social Features and Communication

### holiday_ops.gui.shared.event_dispatcher.pushHOAttached3DRewardsMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### holiday_ops.gui.shared.event_dispatcher.pushHOChallengeRewardsMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### holiday_ops.gui.shared.event_dispatcher.pushHOLevelUpMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.pushHOMasteryRewardsMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### holiday_ops.gui.shared.event_dispatcher.pushHOPiggyBankMultipleRewardsMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### holiday_ops.gui.shared.event_dispatcher.pushHOPiggyBankSingleRewardMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### holiday_ops.gui.shared.event_dispatcher.pushHOQuestRewardsMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Progression and Economy

### holiday_ops.gui.shared.event_dispatcher.pushHOSackOwnerMissionCompletedMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.shared.event_dispatcher.pushHOSacksRareLootMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.showAboutEvent

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.showBundlePurchaseDialog

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.showCelebrityAnimationWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Animation, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.showCelebrityStories

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.showGiftMachineTokenPurchaseDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resourceType, amount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### holiday_ops.gui.shared.event_dispatcher.showHOGiftMachineLootListView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.showHOHangarNameSelectionWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### holiday_ops.gui.shared.event_dispatcher.showHOInfoViewWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### holiday_ops.gui.shared.event_dispatcher.showHOLevelUpWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.showHOMasteryProgressioDialog

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.showHOPetRewardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### holiday_ops.gui.shared.event_dispatcher.showHOResourcesIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.showHolidayOpsMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (objectName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.shared.event_dispatcher.showSurpriseGiftWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

## Relationships

- holiday_ops.gui.shared.event_dispatcher.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.shared.event_dispatcher.HolidayOpsGFNotificationTemplates - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand - **INHERITS** -> gui.impl.pub.notification_commands.NotificationCommand (Runtime class __bases__)
- holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand.execute (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand.init (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand.fini (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.WindowNotificationCommand.getWindow (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.shared.event_dispatcher.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.releasePostponed (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.lock (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.clear (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.isExecuting (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.hasLock (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.activeQueueLength (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.unlock (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.append (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.postponedCount (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.postponeActive (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.INotificationWindowController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.INotificationWindowController.hasWindow (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.isServiceEnabled (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.leaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.isInFriendHangar (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.getFriendCollectingCooldownTime (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.friendList (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.getBestFriendsResourceData (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.preLeaveFriendHangar (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.collectFriendResources (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.bestFriendList (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.getFriendState (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.enterFriendHangar (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.deleteBestFriend (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.getFriendName (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.getFriendTokens (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.addBestFriend (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.isFriendOnline (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.updateFriendList (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.friendHangarSpaId (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.hasBeenUpdatedOnce (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IFriendServiceController - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IFriendServiceController.maxBestFriendsCount (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- holiday_ops.gui.shared.event_dispatcher.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IGuiLoader.entitiesFactory (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IGuiLoader.scale (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IGuiLoader.resourceManager (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IGuiLoader.uiLogger (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IGuiLoader.formatters (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IGuiLoader.fini (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_METHOD** -> holiday_ops.gui.shared.event_dispatcher.IGuiLoader.init (Runtime class dictionary)
- holiday_ops.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IGuiLoader.layoutManager (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IGuiLoader.windowsManager (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IGuiLoader.systemLocale (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher.IGuiLoader - **DECLARES_PROPERTY** -> holiday_ops.gui.shared.event_dispatcher.IGuiLoader.tutorial (Runtime property descriptor)
- holiday_ops.gui.shared.event_dispatcher - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)