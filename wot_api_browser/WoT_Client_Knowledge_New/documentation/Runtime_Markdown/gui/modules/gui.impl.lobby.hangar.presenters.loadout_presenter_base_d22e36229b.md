# gui.impl.lobby.hangar.presenters.loadout_presenter_base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.loadout_presenter_base
- **Objects:** 217
- **Updated:** 2026-12-02 11:12:11

## Objects

### gui.impl.lobby.hangar.presenters.loadout_presenter_base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/loadout_presenter_base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BaseDealPanel", 
    "BaseSetupModel", 
    "BattleBoosterInteractor", 
    "CACHE_SYNC_REASON", 
    "CONTROLS", 
    "ConsumableInteractor", 
    "Currency", 
    "IGuiLoader", 
    "IItemsCache", 
    "ILoadoutController", 
    "ISettingsCore", 
    "ITankSetupCMHandler", 
    "LoadoutEntityProvider", 
    "LoadoutPresenterBase", 
    "OptDeviceInteractor", 
    "R", 
    "ShellInteractor", 
    "SoundGroups", 
    "TViewModel", 
    "TankSetupAsyncCommandLock", 
    "TankSetupSoundEvents", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "await_callback", 
    "dependency", 
    "g_currentVehicle", 
    "logging", 
    "partial", 
    "playSound", 
    "showHangar", 
    "showModuleInfo", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_IN_STORAGE", 
    "_MONEY", 
    "_ON_VEHICLE_IN_SETUP", 
    "_itemsCache", 
    "_updateDisabled", 
    "addItem", 
    "removeItem", 
    "updateAutoRenewalState", 
    "updateDealPanelPrice"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel._updateDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.updateAutoRenewalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, interactor, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.updateDealPanelPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, items, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.CONTROLS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BACK_DRAFT_INVERSION", 
    "KEYBOARD", 
    "KEYBOARD_IMPORTANT_BINDS", 
    "MOUSE_ARCADE_SENS", 
    "MOUSE_ASSIST_AIM_SENS", 
    "MOUSE_FREECAM_SENS", 
    "MOUSE_HORZ_INVERSION", 
    "MOUSE_SNIPER_SENS", 
    "MOUSE_STRATEGIC_SENS", 
    "MOUSE_VERT_INVERSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ConsumableInteractor__installedIndices", 
    "_createAutoRenewal", 
    "applyQuit", 
    "buyMore", 
    "confirm", 
    "getVehicleAfterInstall", 
    "revert", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Localization and Text, Progression and Economy

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clearInteractor", 
    "interactor", 
    "onInteractorUpdated", 
    "onResetItem", 
    "onSlotSelected", 
    "onSpecializationSelect", 
    "onUpdateFromItem", 
    "setInteractor"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController.clearInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController.interactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController.setInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getSelectedSetup", 
    "getVehicleItem", 
    "sendSlotAction", 
    "setLastSlotAction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.getSelectedSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.getVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler"
}

**Additional Topics:** Vehicles, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.sendSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.setLastSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider.setInteractingItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider.updateDataProviderItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onApply

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._interactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onCurrencyUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onDragAndDropSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onRevert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onSlotSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, sectionName, sectionSwitched)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID, actionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._updateDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._updateInteractor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.getSelectedSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.getVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.sendSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.setLastSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor._OptDeviceInteractor__canInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.changeSlotItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.deconstructProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.demountItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.demountProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.setItemInCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.updateAmmunitionPanelChangedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.upgradeModule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_createAutoRenewal", 
    "_playerLayout", 
    "_resetPlayerLayout", 
    "affectsTTC", 
    "applyQuit", 
    "changeShell", 
    "changeSlotsOrderByIntCD", 
    "confirm", 
    "getChangedList", 
    "getCurrentLayout", 
    "getCurrentShellSlotID", 
    "getInstalledLayout", 
    "getName", 
    "getPlayerLayout", 
    "getSetupLayout", 
    "getVehicleAfterInstall", 
    "hasChanged", 
    "isPlayerLayout", 
    "revert", 
    "setItem", 
    "showExitConfirmDialog", 
    "swapSlots", 
    "updateFrom"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.interactors.base.BaseInteractor"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor._resetPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.changeShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.changeSlotsOrderByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newShellIntCDsOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getChangedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getCurrentShellSlotID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.hasChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.isPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TViewModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_TankSetupAsyncCommandLock__inProcess", 
    "_lock", 
    "_unlock", 
    "isLocked", 
    "tryAsyncCommand", 
    "tryAsyncCommandWithCallback"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock._lock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock._unlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock.tryAsyncCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupSoundEvents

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent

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

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.loadout_presenter_base._logger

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
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Logging and Diagnostics

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.partial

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.showModuleInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemCD, vehicleDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.loadout_presenter_base.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ITankSetupCMHandler.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.opt_device.BaseOptDeviceInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor._OptDeviceInteractor__canInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.setItemInCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.demountItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.changeSlotItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.deconstructProcess (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.upgradeModule (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.updateAmmunitionPanelChangedItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.OptDeviceInteractor.demountProcess (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IGuiLoader.tutorial (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController.interactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController.setInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ILoadoutController.clearInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock._unlock (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock.tryAsyncCommandWithCallback (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock._lock (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock.isLocked (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupAsyncCommandLock.tryAsyncCommand (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.consumable.BaseConsumableInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ConsumableInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._updateInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onCurrencyUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._revertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._interactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.createSlotActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._selectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onRevert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onSlotSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onDragAndDropSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._LoadoutPresenterBase__onApply (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseSetupModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider.updateDataProviderItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider.setInteractingItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutEntityProvider.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.changeSlotsOrderByIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getCurrentShellSlotID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ShellInteractor.changeShell (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.CONTROLS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.TankSetupSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.BattleBoosterInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.loadout_presenter_base - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)