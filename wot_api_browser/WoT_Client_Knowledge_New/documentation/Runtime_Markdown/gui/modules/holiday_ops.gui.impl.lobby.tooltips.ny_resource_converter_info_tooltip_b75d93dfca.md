# holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip
- **Objects:** 93
- **Updated:** 2026-12-02 11:19:34

## Objects

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_resource_converter_info_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ConverterInfoTooltipType", 
    "HoResourceConverterInfoTooltipModel", 
    "IHolidayOpsController", 
    "NyResourceConverterInfoTooltip", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ConverterInfoTooltipType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "FROM", 
    "TO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ConverterInfoTooltipType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ConverterInfoTooltipType"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getMultiple", 
    "getTooltipType", 
    "setMultiple", 
    "setTooltipType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.getMultiple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.getTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.setMultiple

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.setTooltipType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_NyResourceConverterInfoTooltip__hoController", 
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

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, XML and Game Configuration

## Relationships

- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ConverterInfoTooltipType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ConverterInfoTooltipType - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ConverterInfoTooltipType._member_type_ (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.NyResourceConverterInfoTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.setMultiple (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.getMultiple (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.setTooltipType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.HoResourceConverterInfoTooltipModel.getTooltipType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_resource_converter_info_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)