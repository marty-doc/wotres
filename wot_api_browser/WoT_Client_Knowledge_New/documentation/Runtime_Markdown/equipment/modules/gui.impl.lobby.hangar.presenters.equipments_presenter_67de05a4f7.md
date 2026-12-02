# gui.impl.lobby.hangar.presenters.equipments_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.equipments_presenter
- **Objects:** 203
- **Updated:** 2026-12-02 11:12:09

## Objects

### gui.impl.lobby.hangar.presenters.equipments_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/equipments_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BaseSetupModel", 
    "BaseVehSectionContext", 
    "Currency", 
    "DeluxeOptDeviceProvider", 
    "EquipmentsModel", 
    "EquipmentsPresenter", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "IWalletController", 
    "IWotPlusController", 
    "LoadoutEntityProvider", 
    "LoadoutPresenterBase", 
    "ModernisedOptDeviceProvider", 
    "OptDeviceInteractor", 
    "OptDeviceTabs", 
    "R", 
    "SetupTabTooltipView", 
    "SimpleOptDeviceProvider", 
    "SoundGroups", 
    "TankSetupConstants", 
    "TankSetupSoundEvents", 
    "TrophyOptDeviceProvider", 
    "absolute_import", 
    "dependency", 
    "partial", 
    "showDeconstructionDeviceWindow", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "ADD_ONE_SLOT_ACTION", 
    "DECONSTRUCT_SLOT_ACTION", 
    "DEMOUNT_SLOT_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUPS_ACTION", 
    "DEMOUNT_SLOT_FROM_SETUP_ACTION", 
    "DESTROY_SLOT_ACTION", 
    "DRAG_AND_DROP_SLOT_ACTION", 
    "RETURN_TO_STORAGE_ACTION", 
    "REVERT_SLOT_ACTION", 
    "SELECT_SLOT_ACTION", 
    "SHOW_INFO_SLOT_ACTION", 
    "SWAP_SLOTS_ACTION", 
    "UPGRADE_SLOT_ACTION", 
    "_initialize", 
    "dealPanel", 
    "filter", 
    "getDealPanelType", 
    "getFilterType", 
    "getSlots", 
    "getSlotsType", 
    "getSyncInitiator", 
    "getTabsType", 
    "onAutoRenewalChanged", 
    "onDealCancelled", 
    "onDealConfirmed", 
    "onFilterChanged", 
    "onFilterReset", 
    "onSlotAction", 
    "onTabChanged", 
    "setSlots", 
    "setSyncInitiator", 
    "tabs"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseVehSectionContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BaseVehSectionContext__slotID", 
    "slotID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text, Resources and Configuration

### gui.impl.lobby.hangar.presenters.equipments_presenter.BaseVehSectionContext.slotID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.BaseVehSectionContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text, Resources and Configuration

### gui.impl.lobby.hangar.presenters.equipments_presenter.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.equipments_presenter.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.Currency"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text, Progression and Economy

### gui.impl.lobby.hangar.presenters.equipments_presenter.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.Currency"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.equipments_presenter.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.Currency"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_lobbyCtx", 
    "createSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider._fillHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "getDeluxEquipments", 
    "getDeluxEquipmentsType", 
    "getEquipCoinCount", 
    "getHasChanges", 
    "getHasModernizedEquipmentToDisassemble", 
    "getModernizedEquipments", 
    "getModernizedEquipmentsType", 
    "getSimpleEquipments", 
    "getSimpleEquipmentsType", 
    "getTrophyEquipments", 
    "getTrophyEquipmentsType", 
    "onGetMoreCurrency", 
    "setDeluxEquipments", 
    "setEquipCoinCount", 
    "setHasChanges", 
    "setHasModernizedEquipmentToDisassemble", 
    "setModernizedEquipments", 
    "setSimpleEquipments", 
    "setTrophyEquipments"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getDeluxEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getDeluxEquipmentsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getEquipCoinCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getHasChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getHasModernizedEquipmentToDisassemble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getModernizedEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getModernizedEquipmentsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getSimpleEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getSimpleEquipmentsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getTrophyEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getTrophyEquipmentsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setDeluxEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setEquipCoinCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setHasChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setHasModernizedEquipmentToDisassemble

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setModernizedEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setSimpleEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setTrophyEquipments

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_EquipmentsPresenter__itemsCache", 
    "_EquipmentsPresenter__onDeconstructed", 
    "_EquipmentsPresenter__onDemountItem", 
    "_EquipmentsPresenter__onGetMoreCurrency", 
    "_EquipmentsPresenter__onUpgradeItem", 
    "_EquipmentsPresenter__onWotPlusStatusChanged", 
    "_EquipmentsPresenter__wallet", 
    "_EquipmentsPresenter__wotPlusCtrl", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateModel", 
    "createSlotActions", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deconstructedItemsOnVehicle, upgradItemPair)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onDemountItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "clear", 
    "setInteractingItem", 
    "updateDataProviderItems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider.setInteractingItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider.updateDataProviderItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "_LoadoutPresenterBase__clearInteractor", 
    "_LoadoutPresenterBase__confirmDialogInShowing", 
    "_LoadoutPresenterBase__gui", 
    "_LoadoutPresenterBase__itemsCache", 
    "_LoadoutPresenterBase__loadoutController", 
    "_LoadoutPresenterBase__onAcceptComplete", 
    "_LoadoutPresenterBase__onApply", 
    "_LoadoutPresenterBase__onAutoRenewalChanged", 
    "_LoadoutPresenterBase__onCacheResync", 
    "_LoadoutPresenterBase__onDealCancelled", 
    "_LoadoutPresenterBase__onDealConfirmed", 
    "_LoadoutPresenterBase__onItemUpdated", 
    "_LoadoutPresenterBase__onResetItem", 
    "_LoadoutPresenterBase__onSelectItem", 
    "_LoadoutPresenterBase__onSettingsApplied", 
    "_LoadoutPresenterBase__onShowItemInfo", 
    "_LoadoutPresenterBase__onSpecializationSelect", 
    "_LoadoutPresenterBase__onUpdateFromItem", 
    "_LoadoutPresenterBase__settingsCore", 
    "_LoadoutPresenterBase__update", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_finalize", 
    "_getCallbacks", 
    "_getDealPanel", 
    "_getEvents", 
    "_interactor", 
    "_onCurrencyUpdate", 
    "_onDragAndDropSlots", 
    "_onLoading", 
    "_onRevert", 
    "_onRevertItem", 
    "_onSlotAction", 
    "_onSlotSelected", 
    "_onSwapSlots", 
    "_revertItem", 
    "_selectItem", 
    "_swapSlots", 
    "_updateDealPanel", 
    "_updateInteractor", 
    "_updateModel", 
    "createSlotActions", 
    "getSelectedSetup", 
    "getVehicleItem", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent", 
    "gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._interactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onCurrencyUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onDragAndDropSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onRevert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onSlotSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, sectionName, sectionSwitched)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID, actionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._updateDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._updateInteractor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.getSelectedSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.getVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.sendSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.setLastSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_sortItems", 
    "createSlot", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._fillHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._sortItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_OptDeviceInteractor__canInstall", 
    "changeSlotItem", 
    "confirm", 
    "deconstructProcess", 
    "demountItem", 
    "demountProcess", 
    "getVehicleAfterInstall", 
    "revert", 
    "setItemInCurrentLayout", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateAmmunitionPanelChangedItems", 
    "updateFrom", 
    "upgradeModule"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor._OptDeviceInteractor__canInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.changeSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.deconstructProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.demountItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.demountProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.setItemInCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.updateAmmunitionPanelChangedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.upgradeModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "DELUXE", 
    "MODERNIZED", 
    "SIMPLE", 
    "TROPHY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView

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

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.SimpleOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.SimpleOptDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.SimpleOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "APPLY_DEFAULT", 
    "APPLY_TYPE", 
    "APPLY_VEHICLE", 
    "BATTLE_ABILITIES", 
    "BATTLE_BOOSTERS", 
    "CONSUMABLES", 
    "CREW_BOOSTERS", 
    "EMPTY", 
    "EQUIP_COIN_INFO_TOOLTIP", 
    "OPT_DEVICES", 
    "SHELLS", 
    "SPECIAL_SETUP_INFO_SLOT_TOOLTIP", 
    "TAB_MODERNIZED", 
    "TAB_SIMPLE", 
    "TOGGLE_CAMOUFLAGE", 
    "TOGGLE_SHELLS", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupConstants"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupSoundEvents

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACCEPT", 
    "AMMO_SINGLE_MINUS", 
    "AMMO_SINGLE_PLUS", 
    "CONSUMABLES_DEMOUNT", 
    "CONSUMABLES_MOUNT", 
    "EQUIPMENT_BONUS", 
    "EQUIPMENT_DEMOUNT", 
    "EQUIPMENT_DEMOUNT_KIT", 
    "EQUIPMENT_DESTROY", 
    "EQUIPMENT_MOUNT", 
    "EQUIPMENT_SLOT_PREFIX", 
    "EQUIPMENT_SWAP", 
    "INSTRUCTIONS_DEMOUNT", 
    "INSTRUCTIONS_EQUIP_NOT_SUITABLE", 
    "INSTRUCTIONS_MOUNT", 
    "RTPC_SHELLS_PROGRESS_BAR", 
    "SELECT_VIEW", 
    "STATE_PLACE", 
    "STATE_PLACE_ENTER", 
    "STATE_PLACE_GARAGE", 
    "VIEW_ENTER", 
    "VIEW_EXIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Sound and Audio, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_fillHighlight", 
    "_getItemCriteria", 
    "_getItemSortKey", 
    "_isInstallAllowed", 
    "_sortItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider"
  ]
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._fillHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._getItemSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._isInstallAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._sortItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider"
}

### gui.impl.lobby.hangar.presenters.equipments_presenter.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.showDeconstructionDeviceWindow

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.hangar.presenters.equipments_presenter.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.equipments_presenter.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.presenters.equipments_presenter.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor._OptDeviceInteractor__canInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.setItemInCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.demountItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.deconstructProcess (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.upgradeModule (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.updateAmmunitionPanelChangedItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceInteractor.demountProcess (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setDeluxEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getSimpleEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setEquipCoinCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getHasModernizedEquipmentToDisassemble (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getDeluxEquipmentsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setHasModernizedEquipmentToDisassemble (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getTrophyEquipmentsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setModernizedEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getTrophyEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setSimpleEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getDeluxEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getEquipCoinCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.setTrophyEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getModernizedEquipments (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getModernizedEquipmentsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel.getSimpleEquipmentsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.SimpleOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.SimpleOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.SimpleOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._isInstallAllowed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.TrophyOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._updateInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onCurrencyUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._revertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._interactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.createSlotActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._selectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onRevert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onSlotSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onDragAndDropSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutPresenterBase._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.SetupTabTooltipView.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.DeluxeOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._sortItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.ModernisedOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.equipments_presenter.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseVehSectionContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.BaseVehSectionContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.equipments_presenter.BaseVehSectionContext.slotID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.opt_device.BaseOptDeviceProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider._getItemSortKey (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.DeluxeOptDeviceProvider._fillHighlight (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.OptDeviceTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.Currency - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.Currency - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.Currency - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.TankSetupSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter.createSlotActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onDemountItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.EquipmentsPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider.updateDataProviderItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider.setInteractingItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.LoadoutEntityProvider.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getTier (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.equipments_presenter.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)