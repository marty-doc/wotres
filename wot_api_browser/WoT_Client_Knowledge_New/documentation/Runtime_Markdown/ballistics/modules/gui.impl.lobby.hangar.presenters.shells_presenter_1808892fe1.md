# gui.impl.lobby.hangar.presenters.shells_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.shells_presenter
- **Objects:** 191
- **Updated:** 2026-12-02 11:12:13

## Objects

### gui.impl.lobby.hangar.presenters.shells_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/shells_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BASE_SHELL_PARAMETERS", 
    "BuyPriceModelBuilder", 
    "GUI_ITEM_TYPE", 
    "IExchangeRatesWithDiscountsProvider", 
    "IItemsCache", 
    "IWalletController", 
    "LoadoutEntityProvider", 
    "LoadoutPresenterBase", 
    "ShellDealPanel", 
    "ShellInteractor", 
    "ShellModel", 
    "ShellProvider", 
    "ShellTabs", 
    "ShellsModel", 
    "ShellsPresenter", 
    "TankSetupConstants", 
    "TankSetupGroupsId", 
    "_MIN_MECHANIC_PRIORITY", 
    "absolute_import", 
    "chain", 
    "createShellMechanicsModels", 
    "createShellMechanicsSubtypesModel", 
    "createShellSpecificationModel", 
    "dependency", 
    "fillViewModelsArray", 
    "first", 
    "g_currentVehicle", 
    "getLobbyStateMachine", 
    "getMechanicParameters", 
    "getShellParameters", 
    "getShellsLoadSize", 
    "sound_helpers", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_createPriceItemModel", 
    "_itemsCache", 
    "fillPriceItemModel", 
    "fillPriceModel"
  ], 
  "bases": [
    "gui.impl.wrappers.user_compound_price_model.PriceModelBuilder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder._createPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder.fillPriceItemModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder.fillPriceModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.GUI_ITEM_TYPE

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "exchange", 
    "freeXpTranslation", 
    "get", 
    "goldToCredits"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.exchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currency, toCurrency, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.freeXpTranslation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rateType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.goldToCredits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController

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

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider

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

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider.setInteractingItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider.updateDataProviderItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._interactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onCurrencyUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onDragAndDropSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onRevert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onSlotSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, sectionName, sectionSwitched)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID, actionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._updateDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._updateInteractor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.getSelectedSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.getVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.sendSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.setLastSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellDealPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "addItem"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellDealPanel.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellDealPanel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor._resetPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.affectsTTC

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.changeShell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.changeSlotsOrderByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, newShellIntCDsOrder)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getChangedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getCurrentLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getCurrentShellSlotID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getInstalledLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getSetupLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.hasChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.isPlayerLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.showExitConfirmDialog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.swapSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_initialize", 
    "getBuyCount", 
    "getCount", 
    "getDelta", 
    "getInDepotCount", 
    "getIntCD", 
    "getIsMounted", 
    "getIsMountedMoreThanOne", 
    "getItemInstalledSetupIdx", 
    "getItemPriceType", 
    "getItemsCount", 
    "getKind", 
    "getMechanics", 
    "getMechanicsSubtypes", 
    "getMechanicsSubtypesType", 
    "getMechanicsType", 
    "getPriceType", 
    "getPropertiesList", 
    "getPropertiesListType", 
    "getTotalPriceType", 
    "getType", 
    "getValue", 
    "itemPrice", 
    "price", 
    "setBuyCount", 
    "setCount", 
    "setDelta", 
    "setInDepotCount", 
    "setIntCD", 
    "setIsMounted", 
    "setIsMountedMoreThanOne", 
    "setItemInstalledSetupIdx", 
    "setItemsCount", 
    "setKind", 
    "setMechanics", 
    "setMechanicsSubtypes", 
    "setPropertiesList", 
    "setType", 
    "setValue", 
    "totalPrice"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getBuyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getInDepotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getIsMounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getIsMountedMoreThanOne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getItemInstalledSetupIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getItemPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanicsSubtypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanicsSubtypesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanicsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getPropertiesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getPropertiesListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getTotalPriceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.itemPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.price

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setBuyCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setInDepotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setIsMounted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setIsMountedMoreThanOne

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setItemInstalledSetupIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setMechanicsSubtypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setPropertiesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.totalPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_fillSpecification", 
    "_itemsCache", 
    "createSlot", 
    "fillArray", 
    "getItemViewModel", 
    "updateArray", 
    "updateItems", 
    "updateSlot"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider._fillSpecification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.createSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.fillArray

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.getItemViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.updateArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, array, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.updateItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.updateSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "ALL", 
    "SHELLS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getAmmoMaxSize", 
    "getAutoloadEnabled", 
    "getClip", 
    "getHasChanges", 
    "getInstalledCount", 
    "getShells", 
    "getShellsType", 
    "onShellUpdate", 
    "setAmmoMaxSize", 
    "setAutoloadEnabled", 
    "setClip", 
    "setHasChanges", 
    "setInstalledCount", 
    "setShells"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getAmmoMaxSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getAutoloadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getClip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getHasChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getInstalledCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getShellsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setAmmoMaxSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setAutoloadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setClip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setHasChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setInstalledCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ShellsPresenter__createShellItem", 
    "_ShellsPresenter__exchangeRates", 
    "_ShellsPresenter__fillShellItemPriceModel", 
    "_ShellsPresenter__itemsCache", 
    "_ShellsPresenter__onShellUpdate", 
    "_ShellsPresenter__updateShellItem", 
    "_ShellsPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getDealPanel", 
    "_getEvents", 
    "_onSlotAction", 
    "_onSwapSlots", 
    "_setHasChanges", 
    "_updateModel", 
    "isShellState"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__createShellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shell, installedShell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellItemPrice, itemPriceModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__onShellUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__updateShellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellModels, shellModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._setHasChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter.isShellState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupConstants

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupConstants"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupGroupsId

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "EQUIPMENT_AND_SHELLS", 
    "OPTIONAL_DEVICES_AND_BOOSTERS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.shells_presenter._MIN_MECHANIC_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.chain

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

chain(*iterables) --> chain object

Return a chain object whose .next() method returns elements from the
first iterable until it is exhausted, then elements from the next
iterable, until all of the iterables are exhausted.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "from_iterable", 
    "next"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.chain.from_iterable

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

chain.from_iterable(iterable) --> chain object

Alternate chain() constructor taking a single iterable argument
that evaluates lazily.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.chain.next

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

x.next() -> the next value, or raise StopIteration

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.shells_presenter.chain"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.createShellMechanicsModels

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.createShellMechanicsSubtypesModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.createShellSpecificationModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (paramName, parameters, mechanic)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.fillViewModelsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (viewModels, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.g_currentVehicle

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

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.shells_presenter.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.getMechanicParameters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (mechanic, parameters)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.getShellParameters

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, shell)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.shells_presenter.getShellsLoadSize

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (gunDescr)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder - **INHERITS** -> gui.impl.wrappers.user_compound_price_model.PriceModelBuilder (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder._createPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder.fillPriceItemModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.BuyPriceModelBuilder.fillPriceModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.chain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.chain - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.chain.from_iterable (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.chain - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.chain.next (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getShells (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setShells (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getClip (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getAutoloadEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getInstalledCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getShellsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setAutoloadEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.getAmmoMaxSize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setInstalledCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setClip (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsModel.setAmmoMaxSize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupGroupsId - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter - **IMPORTS** -> gui.shared.sound_helpers (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._updateInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onCurrencyUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._revertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._interactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.createSlotActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._selectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onRevert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onSlotSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onDragAndDropSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutPresenterBase._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.base.BaseInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.changeSlotsOrderByIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor._resetPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.setItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.isPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getCurrentShellSlotID (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getCurrentLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.affectsTTC (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getInstalledLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getSetupLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.hasChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getPlayerLayout (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.showExitConfirmDialog (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.getChangedList (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellInteractor.changeShell (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellDealPanel - **INHERITS** -> gui.impl.lobby.tank_setup.configurations.base.BaseDealPanel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.base.VehicleBaseArrayProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.getItemViewModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.fillArray (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.createSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.updateItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider._fillSpecification (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.updateSlot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellProvider.updateArray (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__createShellItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter.isShellState (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__updateShellItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._setHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._ShellsPresenter__onShellUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.freeXpTranslation (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.exchange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.get (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.IExchangeRatesWithDiscountsProvider.goldToCredits (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.totalPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setKind (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getItemsCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getPriceType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getItemPriceType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getPropertiesList (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getPropertiesListType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setItemsCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setItemInstalledSetupIdx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setIsMounted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setPropertiesList (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setBuyCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setMechanicsSubtypes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanicsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getItemInstalledSetupIdx (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setDelta (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getInDepotCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setValue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getIsMountedMoreThanOne (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getDelta (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.price (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getTotalPriceType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setIsMountedMoreThanOne (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getIsMounted (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setInDepotCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getIntCD (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanicsSubtypes (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.setMechanics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.itemPrice (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getKind (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getValue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanicsSubtypesType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getMechanics (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellModel.getBuyCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider.updateDataProviderItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider.setInteractingItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.shells_presenter.LoadoutEntityProvider.clear (Runtime class dictionary)