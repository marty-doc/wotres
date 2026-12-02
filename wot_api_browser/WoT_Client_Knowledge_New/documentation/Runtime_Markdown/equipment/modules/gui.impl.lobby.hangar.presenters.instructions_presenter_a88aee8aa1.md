# gui.impl.lobby.hangar.presenters.instructions_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.instructions_presenter
- **Objects:** 113
- **Updated:** 2026-12-02 11:12:10

## Objects

### gui.impl.lobby.hangar.presenters.instructions_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/instructions_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BaseSetupModel", 
    "BaseVehSectionContext", 
    "BattleBoosterInteractor", 
    "BattleBoosterTabs", 
    "CrewBattleBoosterProvider", 
    "Currency", 
    "GUI_ITEM_TYPE", 
    "IWalletController", 
    "InstructionsModel", 
    "InstructionsPresenter", 
    "LoadoutEntityProvider", 
    "LoadoutPresenterBase", 
    "OptDeviceBattleBoosterProvider", 
    "SoundGroups", 
    "TankSetupConstants", 
    "TankSetupSoundEvents", 
    "absolute_import", 
    "dependency", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel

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

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.filter

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.getFilterType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.getSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.getTabsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.setSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.tabs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseVehSectionContext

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

### gui.impl.lobby.hangar.presenters.instructions_presenter.BaseVehSectionContext.slotID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BaseVehSectionContext"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text, Resources and Configuration

### gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor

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

### gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor._createAutoRenewal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor.applyQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor.buyMore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor.confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor.getVehicleAfterInstall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor.revert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor.updateFrom

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor"
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterTabs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "ALL", 
    "CREW", 
    "OPT_DEVICE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_fillDescription", 
    "_fillHighlights", 
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
  ]
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider._fillDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider"
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider._fillHighlights

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider"
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider"
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.Currency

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

### gui.impl.lobby.hangar.presenters.instructions_presenter.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.Currency"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text, Progression and Economy

### gui.impl.lobby.hangar.presenters.instructions_presenter.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.Currency"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.instructions_presenter.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.Currency"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.instructions_presenter.GUI_ITEM_TYPE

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

### gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController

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

### gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getAutoloadEnabled", 
    "getCrewInstructions", 
    "getCrewInstructionsType", 
    "getEquipmentInstructions", 
    "getEquipmentInstructionsType", 
    "getHasChanges", 
    "setAutoloadEnabled", 
    "setCrewInstructions", 
    "setEquipmentInstructions", 
    "setHasChanges"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.getAutoloadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.getCrewInstructions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.getCrewInstructionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.getEquipmentInstructions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.getEquipmentInstructionsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.getHasChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.setAutoloadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.setCrewInstructions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.setEquipmentInstructions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.setHasChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_InstructionsPresenter__onAdd", 
    "_InstructionsPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateInteractor", 
    "_updateModel", 
    "createSlotActions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._InstructionsPresenter__onAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._updateInteractor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider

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

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider.setInteractingItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, interactingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider.updateDataProviderItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase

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

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._interactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onCurrencyUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onDragAndDropSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onRevert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onSlotSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIndex, sectionName, sectionSwitched)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._selectItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, leftID, rightID, actionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._updateDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._updateInteractor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase.getSelectedSetup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase.getVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase.sendSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase.setLastSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase"
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.presenters.instructions_presenter.OptDeviceBattleBoosterProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_fillDescription", 
    "_getItemCriteria"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider"
  ]
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.OptDeviceBattleBoosterProvider._fillDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.OptDeviceBattleBoosterProvider"
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.OptDeviceBattleBoosterProvider._getItemCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.OptDeviceBattleBoosterProvider"
}

### gui.impl.lobby.hangar.presenters.instructions_presenter.TankSetupConstants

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

### gui.impl.lobby.hangar.presenters.instructions_presenter.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.instructions_presenter.TankSetupConstants"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.instructions_presenter.TankSetupSoundEvents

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

## Relationships

- gui.impl.lobby.hangar.presenters.instructions_presenter.OptDeviceBattleBoosterProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.OptDeviceBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.OptDeviceBattleBoosterProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.OptDeviceBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.OptDeviceBattleBoosterProvider._fillDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider - **INHERITS** -> gui.impl.lobby.tank_setup.array_providers.battle_booster.BaseBattleBoosterProvider (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider._getItemCriteria (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider._fillHighlights (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.CrewBattleBoosterProvider._fillDescription (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider.updateDataProviderItems (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider.setInteractingItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutEntityProvider.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.instructions_presenter.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.loadout.base_loadout_model.BaseLoadoutModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.setCrewInstructions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.setEquipmentInstructions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.getCrewInstructions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.getCrewInstructionsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.getHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.setHasChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.getEquipmentInstructionsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.getAutoloadEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.setAutoloadEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsModel.getEquipmentInstructions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseVehSectionContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseVehSectionContext - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseVehSectionContext.slotID (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.instructions_presenter.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.Currency - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.Currency - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.Currency - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor - **INHERITS** -> gui.impl.lobby.tank_setup.interactors.battle_booster.BaseBattleBoosterInteractor (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor.getVehicleAfterInstall (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor.confirm (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor.applyQuit (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor.updateFrom (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor.revert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor._createAutoRenewal (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BattleBoosterInteractor.buyMore (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter.createSlotActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._updateInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.InstructionsPresenter._InstructionsPresenter__onAdd (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController.status (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController.componentsStatuses (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController.isAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController.isNotAvailable (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.instructions_presenter.IWalletController.isSyncing (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.instructions_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.instructions_presenter.TankSetupSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **INHERITS** -> gui.Scaleform.daapi.view.lobby.tank_setup.context_menu.base.ITankSetupCMHandler (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onCacheResync (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onItemUpdated (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._swapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase.getSelectedSetup (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._updateInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase.sendSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onCurrencyUpdate (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._revertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._interactor (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onAcceptComplete (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSpecializationSelect (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onRevertItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._createProvider (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__update (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onShowItemInfo (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSettingsApplied (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase.createSlotActions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase.getVehicleItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._selectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onRevert (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onSlotSelected (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__clearInteractor (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onResetItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onDragAndDropSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__confirmDialogInShowing (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onSelectItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onUpdateFromItem (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._LoadoutPresenterBase__onApply (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.LoadoutPresenterBase._onSlotAction (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.tabs (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.getFilterType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.getSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.getTabsType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.filter (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.setSyncInitiator (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.instructions_presenter.BaseSetupModel.getSlots (Runtime class dictionary)