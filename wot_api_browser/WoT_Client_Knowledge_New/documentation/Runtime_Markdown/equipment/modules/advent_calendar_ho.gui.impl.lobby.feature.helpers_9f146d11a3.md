# advent_calendar_ho.gui.impl.lobby.feature.helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/advent_calendar_ho.gui.impl.lobby.feature.helpers
- **Objects:** 60
- **Updated:** 2026-12-02 10:57:23

## Objects

### advent_calendar_ho.gui.impl.lobby.feature.helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IHolidayOpsController", 
    "absolute_import", 
    "dependency", 
    "isHolidayOpsActive"
  ]
}

**Additional Topics:** User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController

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

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Maps and Environment

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Missions and Objectives

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, User Interface, Hangar and Garage

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface, Social Features and Communication

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** User Interface, Entities and Components

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** User Interface, Animation, Entities and Components

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, User Interface

### advent_calendar_ho.gui.impl.lobby.feature.helpers.isHolidayOpsActive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isSuspended (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.serverSettings (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isFinished (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.currencies (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.requester (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.convertResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.hangToy (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.helpers.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)