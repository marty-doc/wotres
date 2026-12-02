# holiday_ops.gui.impl.lobby.surprise_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.surprise_banner
- **Objects:** 132
- **Updated:** 2026-12-02 11:19:30

## Objects

### holiday_ops.gui.impl.lobby.surprise_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/surprise_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "EventBannerState", 
    "EventBannersContainer", 
    "HOSurpriseBannerTooltip", 
    "IEventsService", 
    "IHolidayOpsController", 
    "R", 
    "SURPRISE_ENTRY_POINT", 
    "SYS_MESSAGE_TYPE", 
    "StandardEventBanner", 
    "SurpriseBanner", 
    "SystemMessages", 
    "Waiting", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_messengerEvents", 
    "isSurpriseBannerAvailable", 
    "registerBannerEntryPointValidator", 
    "registerSurpriseBanner", 
    "showSurpriseGiftWindow"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ANNOUNCE", 
    "FINISHED", 
    "INACTIVE", 
    "INTRO", 
    "IN_PROGRESS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannerState._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.EventBannerState"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_instance", 
    "events", 
    "getEventBanner", 
    "registerEventBanner", 
    "startPersistentListening", 
    "unregisterEventBanner"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.events

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.getEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.registerEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.startPersistentListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.unregisterEventBanner

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventBannerCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip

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
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "finalize", 
    "getEntries", 
    "getEntryData", 
    "isAvailable", 
    "onEventsListChanged", 
    "startListening", 
    "stopListening", 
    "updateEntries"
  ], 
  "bases": [
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.getEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.getEntryData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.startListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.stopListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.updateEntries

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IEventsService"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController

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

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Entities and Components

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### holiday_ops.gui.impl.lobby.surprise_banner.SURPRISE_ENTRY_POINT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

SurpriseEntryPoint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "bannerState", 
    "borderColor", 
    "eventEndDate", 
    "eventStartDate", 
    "fillModel", 
    "hasRewards", 
    "iconsPath", 
    "inProgressDescription", 
    "introDescription", 
    "isMode", 
    "playAppearAnim", 
    "timerText", 
    "timerValue", 
    "title", 
    "videosPath"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.hasRewards

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Progression and Economy

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.iconsPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.timerText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Timers and Scheduling

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.title

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.videosPath

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner"
}

**Additional Topics:** Events and Handlers, File System and Packages, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "NAME", 
    "_SurpriseBanner__eventsService", 
    "_SurpriseBanner__hoController", 
    "_SurpriseBanner__onChatMessageReceived", 
    "_SurpriseBanner__onUpdate", 
    "_SurpriseBanner__response", 
    "bannerState", 
    "borderColor", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "introDescription", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "prepare", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner._SurpriseBanner__onChatMessageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner._SurpriseBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner._SurpriseBanner__response

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** Client-Server Communication, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner"
}

**Additional Topics:** User Interface, Timers and Scheduling

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.surprise_banner.Waiting"
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.isSurpriseBannerAvailable

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.registerBannerEntryPointValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (alias, validator)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.registerSurpriseBanner

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.impl.lobby.surprise_banner.showSurpriseGiftWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.base_event_banner.BaseEventBanner (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.inProgressDescription (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.introDescription (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.iconsPath (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.eventEndDate (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.playAppearAnim (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.eventStartDate (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.isMode (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.borderColor (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.hasRewards (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.title (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.bannerState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.timerValue (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.videosPath (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.StandardEventBanner.timerText (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.cancelCallback (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isOpened (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.rollback (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.show (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isResumeLocked (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.snapshort (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.close (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.hide (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.getSuspendedWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.resume (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.isVisible (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.suspend (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.getWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting.getWaitingView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.Waiting - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.Waiting._Waiting__getWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.surprise_banner - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner._SurpriseBanner__onUpdate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.introDescription (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner._SurpriseBanner__response (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner._SurpriseBanner__onChatMessageReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.onClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.eventEndDate (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.onAppear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.borderColor (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.bannerState (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.timerValue (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.eventStartDate (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.SurpriseBanner.onDisappear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.HOSurpriseBannerTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.registerEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.unregisterEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.getEventBanner (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.startPersistentListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.EventBannersContainer.events (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.surprise_banner - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannerState - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.EventBannerState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.EventBannerState._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.updateEntries (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.getEntries (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.stopListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.getEntryData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.startListening (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.surprise_banner.IEventsService - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.surprise_banner.IEventsService.isAvailable (Runtime property descriptor)