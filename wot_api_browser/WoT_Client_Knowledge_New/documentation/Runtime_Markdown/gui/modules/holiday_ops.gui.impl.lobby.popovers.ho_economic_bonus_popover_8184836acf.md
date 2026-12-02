# holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover
- **Objects:** 147
- **Updated:** 2026-12-02 11:19:25

## Objects

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/popovers/ho_economic_bonus_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "EconomicBonusHelper", 
    "HOEconomicBonusPopover", 
    "HOEconomicBonusSimpleTooltip", 
    "HoEconomicBonusModel", 
    "HoEconomicBonusPopoverModel", 
    "IHolidayOpsController", 
    "IItemsCache", 
    "ISystemMessages", 
    "NyWidgetBonusTooltip", 
    "PopOverViewImpl", 
    "R", 
    "SyncDataKeys", 
    "ViewSettings", 
    "absolute_import", 
    "dependency", 
    "getXpBonusIDbyName", 
    "getXpBonusNameByID", 
    "str", 
    "toPrettyCumulativeBonusValue", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_EconomicBonusHelper__getBonuses", 
    "_EconomicBonusHelper__getBonusesDataByCounter", 
    "_EconomicBonusHelper__itemsCache", 
    "getBonusesDataByToken", 
    "getBonusesDataInventory", 
    "getMaxBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper._EconomicBonusHelper__getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, counts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, counter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper.getBonusesDataByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper.getBonusesDataInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper.getMaxBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_HOEconomicBonusPopover__hoController", 
    "_HOEconomicBonusPopover__itemsCache", 
    "_HOEconomicBonusPopover__onDataUpdated", 
    "_HOEconomicBonusPopover__onEventStateChanged", 
    "_HOEconomicBonusPopover__onSelectBonus", 
    "_HOEconomicBonusPopover__systemMessages", 
    "_HOEconomicBonusPopover__updateEconomicBonus", 
    "_HOEconomicBonusPopover__updateSelectedBonus", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__onDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, keys, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__onEventStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__onSelectBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__updateEconomicBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__updateSelectedBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getBonusValue", 
    "setBonusName", 
    "setBonusValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.getBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.setBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.setBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getBonusError", 
    "getEconomicBonuses", 
    "getEconomicBonusesType", 
    "getSelectedBonusName", 
    "onSelectBonus", 
    "setBonusError", 
    "setEconomicBonuses", 
    "setSelectedBonusName"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getBonusError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getEconomicBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getEconomicBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getSelectedBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.setBonusError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.setEconomicBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.setSelectedBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController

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

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_NyWidgetBonusTooltip__tooltipState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_itemsCache", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip._NyWidgetBonusTooltip__tooltipState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip"
}

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.PopOverViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.PopOverViewImpl.isCloseBtnVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.PopOverViewImpl"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.R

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

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.SyncDataKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "COMPLETED_GUEST_QUESTS", 
    "FRIEND_SLOTS", 
    "HANGAR_NAME_MASK", 
    "INVENTORY_TOYS", 
    "LEVEL", 
    "OBJECTS_LEVELS", 
    "PIGGY_BANK_ACTIVE_ITEM_INDEX", 
    "POINTS", 
    "PREV_HO_LEVEL", 
    "RESOURCE_COLLECTING", 
    "SELECTED_DISCOUNTS", 
    "SLOTS", 
    "STROKE_COUNT", 
    "TOY_COLLECTION", 
    "VEHICLE_BONUS_CHOICES", 
    "XP_BONUS_CHOICE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.getXpBonusIDbyName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xpBonusName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.getXpBonusNameByID

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (xpBonusID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "decode", 
    "encode", 
    "endswith", 
    "find", 
    "format_map", 
    "index", 
    "isidentifier", 
    "isprintable", 
    "join", 
    "maketrans", 
    "no_convert_msg", 
    "partition", 
    "replace", 
    "rfind", 
    "rpartition", 
    "rsplit", 
    "split", 
    "splitlines", 
    "startswith", 
    "translate", 
    "unorderable_err"
  ], 
  "bases": [
    "__builtin__.unicode"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.decode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.encode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.endswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.find

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.format_map

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.index

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.isidentifier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.isprintable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.join

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, iterable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.maketrans

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.partition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.rfind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.rpartition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.rsplit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.split

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.splitlines

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.startswith

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.translate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, table)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.toPrettyCumulativeBonusValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.waitForSync (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.items (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.update (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.fini (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.init (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.proto (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.destroy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.pushMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__onEventStateChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__updateSelectedBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__onSelectBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._getEvents (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__updateEconomicBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusPopover._HOEconomicBonusPopover__onDataUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper.getBonusesDataInventory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper.getBonusesDataByToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper._EconomicBonusHelper__getBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper.getMaxBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.setBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.getBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.setBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusModel.getBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.PopOverViewImpl - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.PopOverViewImpl - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **INHERITS** -> __builtin__.unicode (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.rpartition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.endswith (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.splitlines (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.find (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.index (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.isprintable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.format_map (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.rsplit (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.decode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.split (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.encode (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.translate (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.startswith (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.replace (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.join (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.partition (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.rfind (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.maketrans (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.str.isidentifier (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HOEconomicBonusSimpleTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getSelectedBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getBonusError (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getEconomicBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.setEconomicBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.setSelectedBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.setBonusError (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.HoEconomicBonusPopoverModel.getEconomicBonusesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.NyWidgetBonusTooltip._NyWidgetBonusTooltip__tooltipState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.popovers.ho_economic_bonus_popover.SyncDataKeys - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)