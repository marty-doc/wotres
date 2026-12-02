# holiday_ops.ho_factory

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.ho_factory
- **Objects:** 136
- **Updated:** 2026-12-02 11:19:47

## Objects

### holiday_ops.ho_factory

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/ho_factory.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "CommandsProcessor", 
    "CurrentHOConstants", 
    "HORequester", 
    "HolidayOpsController", 
    "HolidayOpsFactory", 
    "IFestivityFactory", 
    "absolute_import"
  ]
}

### holiday_ops.ho_factory.CommandsProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "addResource", 
    "addToys", 
    "applyVariadicDiscount", 
    "buyCelebrityQuest", 
    "buyMarketplaceItem", 
    "buyMasteryReward", 
    "buyNyCoins", 
    "buyObjectLevel", 
    "buySack", 
    "chooseXPBonus", 
    "collectResources", 
    "convertResources", 
    "getNYPiggyBankRewards", 
    "hangToy", 
    "sendSeen", 
    "setHangarName"
  ], 
  "bases": [
    "festivity.base.BaseFestivityProcessor"
  ]
}

**Additional Topics:** Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.addResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, count, resType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration, Resources and Configuration

### holiday_ops.ho_factory.CommandsProcessor.addToys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.applyVariadicDiscount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.buyCelebrityQuest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Missions and Objectives, Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.buyMarketplaceItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.buyMasteryReward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### holiday_ops.ho_factory.CommandsProcessor.buyNyCoins

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.buyObjectLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.buySack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.collectResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Resources and Configuration, Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Resources and Configuration, Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.getNYPiggyBankRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration, Progression and Economy

### holiday_ops.ho_factory.CommandsProcessor.hangToy

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.sendSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.ho_factory.CommandsProcessor.setHangarName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.CommandsProcessor"
}

**Additional Topics:** Hangar and Garage, Platform and System Integration

### holiday_ops.ho_factory.CurrentHOConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ARCHIVE_PDATA_KEY", 
    "ARCHIVE_YEAR_KEY", 
    "PDATA_KEY", 
    "TOYS", 
    "TOY_BONUS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.ho_factory.HORequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_itemsCache", 
    "_preprocessValidData", 
    "_requestCache", 
    "dataKey", 
    "getAtmPoints", 
    "getChosenXPBonus", 
    "getHangarNameMask", 
    "getMaxLevel", 
    "getObjectsLevels", 
    "getPiggyBankActiveItemIndex", 
    "getPrevHOLevel", 
    "getResourceCollecting", 
    "getSelectedDiscounts", 
    "getSlotsData", 
    "getTokenCount", 
    "getToyCollection", 
    "getToys", 
    "getVehicleBonusChoices", 
    "isTokenReceived"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester"
  ]
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Platform and System Integration

### holiday_ops.ho_factory.HORequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getAtmPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getChosenXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Hangar and Garage, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getObjectsLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getPiggyBankActiveItemIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getPrevHOLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, yearName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getResourceCollecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Resources and Configuration

### holiday_ops.ho_factory.HORequester.getSelectedDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getToyCollection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HORequester.getVehicleBonusChoices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives, Vehicles

### holiday_ops.ho_factory.HORequester.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HORequester"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.HolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 99, 
  "attribute_names": [
    "_HolidayOpsController__clear", 
    "_HolidayOpsController__createLevels", 
    "_HolidayOpsController__disconnectLSM", 
    "_HolidayOpsController__eventsDataUpdate", 
    "_HolidayOpsController__getCurrentToys", 
    "_HolidayOpsController__getDefaultEnvironmentState", 
    "_HolidayOpsController__getEventState", 
    "_HolidayOpsController__hangarSpace", 
    "_HolidayOpsController__heroTankController", 
    "_HolidayOpsController__onClientUpdated", 
    "_HolidayOpsController__onEventsDataChanged", 
    "_HolidayOpsController__onFriendHangarEnter", 
    "_HolidayOpsController__onFriendHangarExit", 
    "_HolidayOpsController__onServerSettingsChanged", 
    "_HolidayOpsController__onSpaceRefresh", 
    "_HolidayOpsController__onSwitchView", 
    "_HolidayOpsController__platoonController", 
    "_HolidayOpsController__restorePlayerState", 
    "_HolidayOpsController__setState", 
    "_HolidayOpsController__showSystemMessage", 
    "_HolidayOpsController__storePlayerState", 
    "_HolidayOpsController__updateFriendHangar", 
    "_eventsCache", 
    "_friendService", 
    "_itemsCache", 
    "_onLoadingMilestoneReached", 
    "_systemMessages", 
    "addResource", 
    "addToys", 
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "fini", 
    "getAllCollectedToysId", 
    "getAllToysDescrsByType", 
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
    "hangToys", 
    "init", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onAccountBecomePlayer", 
    "onAvatarBecomePlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted", 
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
    "surpriseBannerHelper", 
    "switchEnvironmentState"
  ], 
  "bases": [
    "holiday_ops.skeletons.game_control.IHolidayOpsController", 
    "gui.prb_control.entities.listener.IGlobalListener"
  ]
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__createLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__disconnectLSM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__eventsDataUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__getCurrentToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__getDefaultEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Maps and Environment

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__getEventState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onClientUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onEventsDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Events and Handlers

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onFriendHangarEnter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Social Features and Communication

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onFriendHangarExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Social Features and Communication

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Resources and Configuration, XML and Game Configuration

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onSpaceRefresh

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onSwitchView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__restorePlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Replays and Battle Recording, Store and Purchases

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__showSystemMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Platform and System Integration

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__storePlayerState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Replays and Battle Recording, Store and Purchases

### holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__updateFriendHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInFriend)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage, Social Features and Communication

### holiday_ops.ho_factory.HolidayOpsController._onLoadingMilestoneReached

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (milestoneName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.addResource

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.ho_factory.HolidayOpsController.addToys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### holiday_ops.ho_factory.HolidayOpsController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getAllToysDescrsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Maps and Environment

### holiday_ops.ho_factory.HolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.ho_factory.HolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### holiday_ops.ho_factory.HolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Hangar and Garage

### holiday_ops.ho_factory.HolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.ho_factory.HolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.ho_factory.HolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.ho_factory.HolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.hangToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### holiday_ops.ho_factory.HolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.onAvatarBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Social Features and Communication

### holiday_ops.ho_factory.HolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Missions and Objectives

### holiday_ops.ho_factory.HolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.ho_factory.HolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Resources and Configuration, XML and Game Configuration

### holiday_ops.ho_factory.HolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Hangar and Garage

### holiday_ops.ho_factory.HolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Social Features and Communication

### holiday_ops.ho_factory.HolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Battle Interface and HUD

### holiday_ops.ho_factory.HolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.ho_factory.HolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.ho_factory.HolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.ho_factory.HolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface

### holiday_ops.ho_factory.HolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsController.switchEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsController"
}

**Additional Topics:** Entities and Components, Maps and Environment

### holiday_ops.ho_factory.HolidayOpsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getController", 
    "getDataSyncKey", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "skeletons.festivity_factory.IFestivityFactory"
  ]
}

### holiday_ops.ho_factory.HolidayOpsFactory.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsFactory"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.HolidayOpsFactory.getDataSyncKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsFactory"
}

**Additional Topics:** Client-Server Communication

### holiday_ops.ho_factory.HolidayOpsFactory.getProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsFactory"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.ho_factory.HolidayOpsFactory.getRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.HolidayOpsFactory"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

### holiday_ops.ho_factory.IFestivityFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getController", 
    "getProcessor", 
    "getRequester"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### holiday_ops.ho_factory.IFestivityFactory.getController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.IFestivityFactory"
}

**Additional Topics:** Entities and Components

### holiday_ops.ho_factory.IFestivityFactory.getProcessor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.IFestivityFactory"
}

**Additional Topics:** Platform and System Integration

### holiday_ops.ho_factory.IFestivityFactory.getRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.ho_factory.IFestivityFactory"
}

**Additional Topics:** Client-Server Communication, Missions and Objectives

## Relationships

- holiday_ops.ho_factory.CommandsProcessor - **INHERITS** -> festivity.base.BaseFestivityProcessor (Runtime class __bases__)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.buyObjectLevel (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.chooseXPBonus (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.buyMasteryReward (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.getNYPiggyBankRewards (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.buyNyCoins (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.convertResources (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.hangToy (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.buyCelebrityQuest (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.buySack (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.addResource (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.sendSeen (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.addToys (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.applyVariadicDiscount (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.buyMarketplaceItem (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.collectResources (Runtime class dictionary)
- holiday_ops.ho_factory.CommandsProcessor - **DECLARES_METHOD** -> holiday_ops.ho_factory.CommandsProcessor.setHangarName (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsFactory - **INHERITS** -> skeletons.festivity_factory.IFestivityFactory (Runtime class __bases__)
- holiday_ops.ho_factory.HolidayOpsFactory - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsFactory.getProcessor (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsFactory - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsFactory.getController (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsFactory - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsFactory.getDataSyncKey (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsFactory - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsFactory.getRequester (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getVehicleBonusChoices (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getToys (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.isTokenReceived (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getToyCollection (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getSlotsData (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getTokenCount (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getPrevHOLevel (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getMaxLevel (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester._requestCache (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getPiggyBankActiveItemIndex (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getSelectedDiscounts (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getHangarNameMask (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getAtmPoints (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getChosenXPBonus (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester._preprocessValidData (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getObjectsLevels (Runtime class dictionary)
- holiday_ops.ho_factory.HORequester - **DECLARES_METHOD** -> holiday_ops.ho_factory.HORequester.getResourceCollecting (Runtime class dictionary)
- holiday_ops.ho_factory.CurrentHOConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.ho_factory.IFestivityFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.ho_factory.IFestivityFactory - **DECLARES_METHOD** -> holiday_ops.ho_factory.IFestivityFactory.getProcessor (Runtime class dictionary)
- holiday_ops.ho_factory.IFestivityFactory - **DECLARES_METHOD** -> holiday_ops.ho_factory.IFestivityFactory.getController (Runtime class dictionary)
- holiday_ops.ho_factory.IFestivityFactory - **DECLARES_METHOD** -> holiday_ops.ho_factory.IFestivityFactory.getRequester (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **INHERITS** -> holiday_ops.skeletons.game_control.IHolidayOpsController (Runtime class __bases__)
- holiday_ops.ho_factory.HolidayOpsController - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__getEventState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__setState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.fini (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.onAccountBecomePlayer (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.ho_factory.HolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__disconnectLSM (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__storePlayerState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.init (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__clear (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.switchEnvironmentState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onEventsDataChanged (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__restorePlayerState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.onDisconnected (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__getCurrentToys (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.ho_factory.HolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onSwitchView (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__getDefaultEnvironmentState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.ho_factory.HolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onFriendHangarExit (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getAllToysDescrsByType (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onClientUpdated (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.onAvatarBecomePlayer (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.addResource (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onSpaceRefresh (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.ho_factory.HolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.ho_factory.HolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.addToys (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onServerSettingsChanged (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__eventsDataUpdate (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.ho_factory.HolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__updateFriendHangar (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.onLobbyStarted (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.ho_factory.HolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.onLobbyInited (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__createLevels (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.hangToys (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__onFriendHangarEnter (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._HolidayOpsController__showSystemMessage (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController._onLoadingMilestoneReached (Runtime class dictionary)
- holiday_ops.ho_factory.HolidayOpsController - **DECLARES_METHOD** -> holiday_ops.ho_factory.HolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)