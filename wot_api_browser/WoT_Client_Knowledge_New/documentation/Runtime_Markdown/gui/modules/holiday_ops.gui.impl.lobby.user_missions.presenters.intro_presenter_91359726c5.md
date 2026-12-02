# holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter
- **Objects:** 143
- **Updated:** 2026-12-02 11:19:37

## Objects

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/user_missions/presenters/intro_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "HolidayOps", 
    "IHolidayOpsController", 
    "IWinbackController", 
    "IntroPresenter", 
    "ViewComponent", 
    "ViewModel", 
    "absolute_import", 
    "dependency", 
    "getHolidayOpsSetting", 
    "setHolidayOpsSetting", 
    "showHOResourcesIntro"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.HolidayOps

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "HO_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "HO_CELEBRITY_ADV_QUESTS_VISITED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_COMPLETED_MASK", 
    "HO_CELEBRITY_DAY_QUESTS_VISITED_MASK", 
    "HO_CHALLENGE_LAST_QUEST_COMPLETION_COUNT", 
    "HO_DAILY_QUESTS_VISITED", 
    "HO_FRIENDS_BANNER_SHOWN", 
    "HO_GIFT_MACHINE_BUY_TOKEN_VISITED", 
    "HO_GIFT_MACHINE_HINT_VISIBLE", 
    "HO_GUEST_ACTIVITY_SHOWN", 
    "HO_IS_HEADQUARTER_VISITED", 
    "HO_LAST_SEEN_COLLECTING_NOTIFY_TIME", 
    "HO_LAST_SEEN_FRIENDS_NOTIFY_TIME", 
    "HO_LAST_SEEN_NO_FRIENDS_NOTIFY_TIME", 
    "HO_MARKET_PLACE_PAGE_VISITED", 
    "HO_MAX_LEVEL_MESSAGE_CLOSE", 
    "HO_NO_FRIENDS_PAGE_RESET_TIME", 
    "HO_RESOURCE_COLLECTING_AVAILABLE", 
    "HO_RESOURCE_FRIENDS_COLLECTING_AVAILABLE", 
    "HO_REWARD_KIT_OPEN", 
    "HO_SACK_INFO_LAST_SELECTED", 
    "HO_SACK_INFO_VISITED", 
    "HO_SACK_OWNER_PAGE_VISITED", 
    "HO_SOMETHING_VISITED_TIMESTAMP", 
    "IS_MARKETPLACE_TUTORIAL_VISITED", 
    "MARKETPLACE_BANNER_VISIBLE", 
    "SETTINGS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Social Features and Communication

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Missions and Objectives, Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "getQuestIdx", 
    "getQuestType", 
    "getWinbackBattlesCountLeft", 
    "hasWinbackOfferToken", 
    "isEnabled", 
    "isFinished", 
    "isModeAvailable", 
    "isProgressionAvailable", 
    "isPromoEnabled", 
    "isWinbackOfferToken", 
    "isWinbackQuest", 
    "onConfigUpdated", 
    "onStateUpdated", 
    "parseOfferToken", 
    "winbackConfig", 
    "winbackPromoURL", 
    "winbackQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.getQuestIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.getQuestType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.getWinbackBattlesCountLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.hasWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Store and Purchases

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isModeAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isProgressionAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Progression and Economy

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isPromoEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isWinbackOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, offerToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Store and Purchases

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isWinbackQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.parseOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Store and Purchases

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.winbackConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.winbackPromoURL

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.winbackQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController"
}

**Additional Topics:** Missions and Objectives, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_IntroPresenter__hoController", 
    "_IntroPresenter__update", 
    "_IntroPresenter__winbackController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter._IntroPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives, Store and Purchases

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.getHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.setHolidayOpsSetting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.showHOResourcesIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Missions and Objectives

## Relationships

- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addResourceProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addCommand (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addStringProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getArray (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addMapProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setNumber (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.rollback (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addArrayProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addRealProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addNumberProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setMap (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getResource (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getString (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.hold (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setBool (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addViewModelProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.transaction (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setViewModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._getReal (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addBoolProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel._addViewProperty (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewModel.commit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter._IntroPresenter__update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IntroPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.parseOfferToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.winbackPromoURL (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isWinbackOfferToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.getQuestType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.getWinbackBattlesCountLeft (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.hasWinbackOfferToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.getQuestIdx (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.winbackConfig (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.winbackQuests (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isWinbackQuest (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isPromoEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isModeAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.IWinbackController.isProgressionAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.user_missions.presenters.intro_presenter.HolidayOps - **INHERITS** -> __builtin__.object (Runtime class __bases__)