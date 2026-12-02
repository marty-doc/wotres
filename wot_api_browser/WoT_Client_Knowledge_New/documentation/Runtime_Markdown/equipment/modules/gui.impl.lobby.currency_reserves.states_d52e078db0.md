# gui.impl.lobby.currency_reserves.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.currency_reserves.states
- **Objects:** 42
- **Updated:** 2026-12-02 11:11:42

## Objects

### gui.impl.lobby.currency_reserves.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/currency_reserves/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "CurrencyReservesState", 
    "CurrencyReservesView", 
    "GuiImplViewLobbyState", 
    "LobbyStateDescription", 
    "R", 
    "ScopeTemplates", 
    "SubScopeTopLayerState", 
    "ViewKey", 
    "backport", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_CurrencyReservesView__onVehiclesSyncCompleted", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_gameSession", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_isPremiumPlusActive", 
    "_itemsCache", 
    "_lobbyContext", 
    "_onClose", 
    "_onConfigModelUpdated", 
    "_onCreditReserveActionButtonClick", 
    "_onCreditReserveInfoButtonClick", 
    "_onGoldReserveActionButtonClick", 
    "_onGoldReserveInfoButtonClick", 
    "_onLoading", 
    "_onPiggyBankChanged", 
    "_onPremiumNotify", 
    "_onServerSettingsChange", 
    "_onWotPlusDataChanged", 
    "_updateCreditReserve", 
    "_updateFreeXpReserve", 
    "_updateGoldReserve", 
    "_updateTimeToOpen", 
    "_wotPlusCtrl", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._CurrencyReservesView__onVehiclesSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Client-Server Communication, Progression and Economy, Vehicles

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Client-Server Communication, Events and Handlers, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._isPremiumPlusActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Resources and Configuration

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onCreditReserveActionButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onCreditReserveInfoButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onGoldReserveActionButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onGoldReserveInfoButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onPiggyBankChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onPremiumNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Store and Purchases

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Client-Server Communication, Progression and Economy, Resources and Configuration

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onWotPlusDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateCreditReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateFreeXpReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateTimeToOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.CurrencyReservesView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.states.CurrencyReservesView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_focusView", 
    "_getViewLoadCtx", 
    "_getViewLoadParams", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.LobbyStateDescription

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "Info"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.LobbyStateDescription"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.ViewKey

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.framework.entities.View._ViewKey"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.SubScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesState - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesState - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onGoldReserveInfoButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._finalize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onPiggyBankChanged (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView.viewModel (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onClose (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._getEvents (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateTimeToOpen (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateCreditReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._CurrencyReservesView__onVehiclesSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._isPremiumPlusActive (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateFreeXpReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onLoading (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._initialize (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onWotPlusDataChanged (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onCreditReserveActionButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._updateGoldReserve (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onGoldReserveActionButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.CurrencyReservesView - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.CurrencyReservesView._onCreditReserveInfoButtonClick (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)