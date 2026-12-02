# holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter
- **Objects:** 150
- **Updated:** 2026-12-02 11:19:28

## Objects

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/presenters/pet_promo_info_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "HOObjects", 
    "IHolidayOpsController", 
    "IPetSystemController", 
    "PetPromoInfoModel", 
    "PetPromoInfoPresenter", 
    "PetsBonus", 
    "PromotionModel", 
    "ViewComponent", 
    "absolute_import", 
    "dependency", 
    "first", 
    "getLastMasteryQuest", 
    "showHOMasteryProgressioDialog", 
    "showHolidayOpsMainView"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.HOObjects

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "ALL", 
    "CELEBRITY", 
    "CELEBRITY_A", 
    "CELEBRITY_GROUP", 
    "CHALLENGE", 
    "FIELD_KITCHEN", 
    "GIFT_MACHINE", 
    "GIFT_MACHINE_SIDE", 
    "MARKETPLACE", 
    "RESOURCES", 
    "SACK_OWNER", 
    "SCULPTURE", 
    "TOWN", 
    "TREE", 
    "UPGRADABLE_GROUP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "PATH", 
    "_initialize", 
    "onChallengeSelect", 
    "onPurchaseSelect"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_PetPromoInfoPresenter__fillModel", 
    "_PetPromoInfoPresenter__hoController", 
    "_PetPromoInfoPresenter__isEqualIDs", 
    "_PetPromoInfoPresenter__onChallengeSelect", 
    "_PetPromoInfoPresenter__onPurchase", 
    "_PetPromoInfoPresenter__petController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "getPathToPlugin", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__isEqualIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__onChallengeSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__onPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter.getPathToPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter"
}

**Additional Topics:** Equipment and Consumables, File System and Packages

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_initialize", 
    "getIsChallengeButtonEnabled", 
    "getIsPromotionEnabled", 
    "getIsPurchaseButtonEnabled", 
    "getPromotionBonuses", 
    "getPromotionBonusesType", 
    "getPromotionPluginPath", 
    "onChallengeSelect", 
    "onPurchaseSelect", 
    "setIsChallengeButtonEnabled", 
    "setIsPromotionEnabled", 
    "setIsPurchaseButtonEnabled", 
    "setPromotionBonuses", 
    "setPromotionPluginPath"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getIsChallengeButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getIsPromotionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getIsPurchaseButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getPromotionBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getPromotionBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getPromotionPluginPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setIsChallengeButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setIsPromotionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setIsPurchaseButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setPromotionBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setPromotionPluginPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel"
}

**Additional Topics:** Animation, Battle Modes and Scenarios, Equipment and Consumables, File System and Packages

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent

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

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent"
}

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.getLastMasteryQuest

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.showHOMasteryProgressioDialog

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.showHolidayOpsMainView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (objectName, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__isEqualIDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__onPurchase (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__fillModel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter.getPathToPlugin (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoPresenter._PetPromoInfoPresenter__onChallengeSelect (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.storageProxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.petProxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.commandSender (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getStateBehavior (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getActiveEvent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.sendFirstClick (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isEnabled (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.addPetDev (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.onStorageExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.onStorageEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetsConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getAvailableNames (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.showEventView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.buyPet (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getBonusConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getActivePet (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.petInHangar (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.selectPetName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.addSynergyDev (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.selectActivePet (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.changePet (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IPetSystemController.isInStorage (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.HOObjects - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setPromotionPluginPath (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setIsPromotionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setIsPurchaseButtonEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getPromotionBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getPromotionPluginPath (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getIsPromotionEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setIsChallengeButtonEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getPromotionBonusesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getIsChallengeButtonEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.getIsPurchaseButtonEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel.setPromotionBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PromotionModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._initChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.dependencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._setChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._registerChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._constructChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.prepare (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._getRoot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.dependents (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._getChild (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.presenters.pet_promo_info_presenter.PetPromoInfoModel._initialize (Runtime class dictionary)