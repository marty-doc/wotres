# gui.impl.lobby.tank_setup.sub_views.deal_base_setup

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.sub_views.deal_base_setup
- **Objects:** 48
- **Updated:** 2026-12-02 11:13:35

## Objects

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/sub_views/deal_base_setup.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "AsyncReturn", 
    "BaseDealPanel", 
    "BaseSetupSubView", 
    "DealBaseSetupSubView", 
    "TankSetupSoundEvents", 
    "await_callback", 
    "playSound", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel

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

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel._updateDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.addItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.removeItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, item, prices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.updateAutoRenewalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, interactor, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.updateDealPanelPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle, items, dealPanelModel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel"
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "_BaseSetupSubView__onSlotAction", 
    "_BaseSetupSubView__slotActions", 
    "_BaseSetupSubView__updateTabVisitedState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_addSlotAction", 
    "_asyncActionLock", 
    "_createFilter", 
    "_createTabsController", 
    "_curSlotID", 
    "_currentTabName", 
    "_filter", 
    "_getSectionContext", 
    "_interactor", 
    "_itemsCache", 
    "_onConfirm", 
    "_onFilterChanged", 
    "_onFilterReset", 
    "_onTabChanged", 
    "_provider", 
    "_removeListeners", 
    "_setTab", 
    "_tabsController", 
    "_updateItemByFilter", 
    "_updateSlots", 
    "_updateTabs", 
    "canQuit", 
    "getInteractor", 
    "onLoading", 
    "onSlotAction", 
    "revertItem", 
    "update", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._BaseSetupSubView__onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._BaseSetupSubView__updateTabVisitedState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._addSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, actionType, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._createFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._createTabsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._getSectionContext

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Resources and Configuration, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onConfirm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onFilterChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onFilterReset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onTabChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._setTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._updateItemByFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._updateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.canQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.getInteractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, currentSlotID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.onSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.revertItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_getDealPanel", 
    "_onAutoRenewalChanged", 
    "_onDealCancelled", 
    "_onDealConfirmed", 
    "_removeListeners", 
    "_updateDealPanel", 
    "canQuit", 
    "update", 
    "updateSlots"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._getDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._onAutoRenewalChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._onDealCancelled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._onDealConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._updateDealPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
}

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView.canQuit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView.updateSlots

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.TankSetupSoundEvents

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

**Additional Topics:** Sound and Audio, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.playSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.sub_views.deal_base_setup.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView - **INHERITS** -> gui.impl.lobby.tank_setup.sub_views.base_setup.BaseSetupSubView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._onAutoRenewalChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._onDealConfirmed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._onDealCancelled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._getDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView._updateDealPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.DealBaseSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._addSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.getInteractor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._updateItemByFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._createTabsController (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.revertItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onConfirm (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._getSectionContext (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onFilterReset (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onTabChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._updateTabs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._createFilter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._setTab (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._BaseSetupSubView__updateTabVisitedState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView.canQuit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._BaseSetupSubView__onSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._onFilterChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseSetupSubView._updateSlots (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.updateAutoRenewalState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.addItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel._updateDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.removeItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.sub_views.deal_base_setup.BaseDealPanel.updateDealPanelPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.sub_views.deal_base_setup.TankSetupSoundEvents - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)