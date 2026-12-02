# comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter
- **Objects:** 97
- **Updated:** 2026-12-02 10:58:43

## Objects

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/hangar/presenters/comp7_light_loadout_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "Comp7LightLoadoutPresenter", 
    "Comp7LightShellsPresenter", 
    "ConsumablesPresenter", 
    "EquipmentsPresenter", 
    "InstructionsPresenter", 
    "LoadoutPresenter", 
    "R", 
    "ShellsPresenter", 
    "_Comp7LightLoadoutStatesObserver", 
    "_LoadoutStatesObserver", 
    "absolute_import", 
    "getLobbyStateMachine", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_STATES_OBSERVER", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getChildComponents"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightShellsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isShellState"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightShellsPresenter.isShellState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_ConsumablesPresenter__onAdd", 
    "_ConsumablesPresenter__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createProvider", 
    "_getCallbacks", 
    "_getEvents", 
    "_onRevertItem", 
    "_updateModel", 
    "createSlotActions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._ConsumablesPresenter__onAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter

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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, deconstructedItemsOnVehicle, upgradItemPair)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onDemountItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter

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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._InstructionsPresenter__onAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._onRevertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._updateInteractor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter.createSlotActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 48, 
  "attribute_names": [
    "_LoadoutPresenter__canChangeVehicle", 
    "_LoadoutPresenter__createVehicleCopy", 
    "_LoadoutPresenter__createVehicleItem", 
    "_LoadoutPresenter__doChangeSetupIndex", 
    "_LoadoutPresenter__getVehicle", 
    "_LoadoutPresenter__isAmmunitionPanelDisabled", 
    "_LoadoutPresenter__isNewSetupLayoutIndexValid", 
    "_LoadoutPresenter__itemsCache", 
    "_LoadoutPresenter__loadoutController", 
    "_LoadoutPresenter__onAcceptComplete", 
    "_LoadoutPresenter__onCacheResync", 
    "_LoadoutPresenter__onChangeSetupIndex", 
    "_LoadoutPresenter__onDoLeaveAction", 
    "_LoadoutPresenter__onItemUpdated", 
    "_LoadoutPresenter__onKickedFromPrebattle", 
    "_LoadoutPresenter__onMembersUpdate", 
    "_LoadoutPresenter__onPanelSlotSelect", 
    "_LoadoutPresenter__onPrebattleLeft", 
    "_LoadoutPresenter__onRevert", 
    "_LoadoutPresenter__onSpecializationSelect", 
    "_LoadoutPresenter__onVehicleChanged", 
    "_LoadoutPresenter__platoonCtrl", 
    "_LoadoutPresenter__setCurrentSection", 
    "_LoadoutPresenter__updateModel", 
    "_STATES_OBSERVER", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController", 
    "_finalize", 
    "_getBackportTooltipData", 
    "_getChildComponents", 
    "_getEquipmentsPairs", 
    "_getEvents", 
    "_getGroupController", 
    "_getListeners", 
    "_onLoading", 
    "_recreateVehicleSetups", 
    "_updateAmmunitionGroupsController", 
    "createToolTip", 
    "getSlotSelectionObserver", 
    "prbDispatcher"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__createVehicleCopy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__createVehicleItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__doChangeSetupIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__isAmmunitionPanelDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__isNewSetupLayoutIndexValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hudGroupID, newLayoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onAcceptComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onChangeSetupIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onDoLeaveAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onItemUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onKickedFromPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onMembersUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onPanelSlotSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId, sectionName, slotIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onPrebattleLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onRevert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onSpecializationSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__setCurrentSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._STATES_OBSERVER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getBackportTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getEquipmentsPairs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getGroupController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._recreateVehicleSetups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._updateAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter.getSlotSelectionObserver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.R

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

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter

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

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__createShellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shell, installedShell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellItemPrice, itemPriceModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__onShellUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__updateShellItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shellModels, shellModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._createProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehInteractingItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

**Additional Topics:** User Interface, Ballistics and Shells, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._setHasChanges

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._updateModel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter.isShellState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._Comp7LightLoadoutStatesObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_stateID"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.presenters.loadout_presenter._LoadoutStatesObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._Comp7LightLoadoutStatesObserver._stateID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._Comp7LightLoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_LoadoutStatesObserver__loadoutController", 
    "_stateID", 
    "clear", 
    "isObservingState", 
    "onEnterState", 
    "onStateChanged"
  ], 
  "bases": [
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver._stateID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.onStateChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Hangar and Garage

### comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.onStateChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver._stateID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.clear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.onEnterState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._LoadoutStatesObserver.isObservingState (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightShellsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.shells_presenter.ShellsPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightShellsPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightShellsPresenter.isShellState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter.LoadoutPresenter (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter._STATES_OBSERVER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.Comp7LightLoadoutPresenter._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getListeners (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onSpecializationSelect (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getEquipmentsPairs (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__setCurrentSection (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onAcceptComplete (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onChangeSetupIndex (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onRevert (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__createVehicleCopy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._createAmmunitionGroupsController (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__getVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__doChangeSetupIndex (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._recreateVehicleSetups (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getGroupController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter.createToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getChildComponents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._updateAmmunitionGroupsController (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._VIEW_MODEL (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onCacheResync (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getBackportTooltipData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__canChangeVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._finalize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__isAmmunitionPanelDisabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onKickedFromPrebattle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter.prbDispatcher (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onItemUpdated (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter.getSlotSelectionObserver (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onVehicleChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onPrebattleLeft (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onDoLeaveAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._onLoading (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._STATES_OBSERVER (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__createVehicleItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onPanelSlotSelect (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__onMembersUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.LoadoutPresenter._LoadoutPresenter__isNewSetupLayoutIndexValid (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._Comp7LightLoadoutStatesObserver - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter._LoadoutStatesObserver (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._Comp7LightLoadoutStatesObserver - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter._Comp7LightLoadoutStatesObserver._stateID (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter.createSlotActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._onRevertItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._createProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ConsumablesPresenter._ConsumablesPresenter__onAdd (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter.createSlotActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._onRevertItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._createProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._updateInteractor (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.InstructionsPresenter._InstructionsPresenter__onAdd (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._createProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._getDealPanel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__createShellItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter.isShellState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._onSwapSlots (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__fillShellItemPriceModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__updateShellItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._setHasChanges (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._updateModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._ShellsPresenter__onShellUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.ShellsPresenter._onSlotAction (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **INHERITS** -> gui.impl.lobby.hangar.presenters.loadout_presenter_base.LoadoutPresenterBase (Runtime class __bases__)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter.createSlotActions (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._getCallbacks (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onDeconstructed (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onUpgradeItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onGetMoreCurrency (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onDemountItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._getEvents (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._EquipmentsPresenter__onWotPlusStatusChanged (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._onRevertItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._createProvider (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.hangar.presenters.comp7_light_loadout_presenter.EquipmentsPresenter._updateModel (Runtime class dictionary)