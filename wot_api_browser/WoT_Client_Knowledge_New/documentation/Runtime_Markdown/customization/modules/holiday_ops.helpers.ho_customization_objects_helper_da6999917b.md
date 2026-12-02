# holiday_ops.helpers.ho_customization_objects_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/holiday_ops.helpers.ho_customization_objects_helper
- **Objects:** 68
- **Updated:** 2026-12-02 11:19:42

## Objects

### holiday_ops.helpers.ho_customization_objects_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/helpers/ho_customization_objects_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CustomizationObjectsHelper", 
    "IHolidayOpsController", 
    "ObjectsConfig", 
    "TOY_OBJECTS_IDS_BY_NAME", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_CustomizationObjectsHelper__hoController", 
    "clear", 
    "getConfig", 
    "getLevel", 
    "isMaxLevel", 
    "onLobbyInited"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration

### holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Maps and Environment

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Hangar and Garage, Entities and Components, Equipment and Consumables

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Social Features and Communication

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Battle Interface and HUD

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.helpers.ho_customization_objects_helper.ObjectsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getObjectByID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration

### holiday_ops.helpers.ho_customization_objects_helper.ObjectsConfig.getObjectByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.helpers.ho_customization_objects_helper.ObjectsConfig"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration

### holiday_ops.helpers.ho_customization_objects_helper._logger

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

## Relationships

- holiday_ops.helpers.ho_customization_objects_helper.ObjectsConfig - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_customization_objects_helper.ObjectsConfig - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.ObjectsConfig.getObjectByID (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper - **IMPORTS** -> logging (Runtime module namespace reference)
- holiday_ops.helpers.ho_customization_objects_helper - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper.getLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper.isMaxLevel (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper.getConfig (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper.clear (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper - **DECLARES_METHOD** -> holiday_ops.helpers.ho_customization_objects_helper.CustomizationObjectsHelper.onLobbyInited (Runtime class dictionary)
- holiday_ops.helpers.ho_customization_objects_helper - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)