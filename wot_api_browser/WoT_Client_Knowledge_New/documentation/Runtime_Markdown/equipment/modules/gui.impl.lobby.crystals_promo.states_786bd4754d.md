# gui.impl.lobby.crystals_promo.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.crystals_promo.states
- **Objects:** 33
- **Updated:** 2026-12-02 11:11:40

## Objects

### gui.impl.lobby.crystals_promo.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crystals_promo/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CrystalsPromoState", 
    "CrystalsPromoView", 
    "GuiImplViewLobbyState", 
    "LobbyStateDescription", 
    "R", 
    "ScopeTemplates", 
    "TopScopeTopLayerState", 
    "TransitionType", 
    "ViewKey", 
    "backport", 
    "registerStates", 
    "registerTransitions", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.CrystalsPromoState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.CrystalsPromoState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.CrystalsPromoState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.CrystalsPromoState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_CrystalsPromoView__appLoader", 
    "_CrystalsPromoView__createConditionModel", 
    "_CrystalsPromoView__fillBattleItemModel", 
    "_CrystalsPromoView__fillBattleTypesByVehicle", 
    "_CrystalsPromoView__goToShopHandler", 
    "_CrystalsPromoView__lobbyContext", 
    "_CrystalsPromoView__onServerSettingsChanged", 
    "_CrystalsPromoView__updateCondition", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_initialize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__createConditionModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (position, win, defeat)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__fillBattleItemModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__fillBattleTypesByVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleTypes, levelInfo, vehicleInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView"
}

**Additional Topics:** User Interface, Battle Logic, Vehicles

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__goToShopHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView"
}

**Additional Topics:** User Interface, Events and Handlers, Store and Purchases

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView"
}

**Additional Topics:** User Interface, Client-Server Communication, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__updateCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.CrystalsPromoView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crystals_promo.states.CrystalsPromoView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState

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

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.LobbyStateDescription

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

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.LobbyStateDescription"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState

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

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.TransitionType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EXTERNAL", 
    "INTERNAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.TransitionType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crystals_promo.states.TransitionType"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.crystals_promo.states.ViewKey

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

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.crystals_promo.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.crystals_promo.states.CrystalsPromoState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoState - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoState - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoState - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__updateCondition (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoView._finalize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoView._onLoading (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoView._initialize (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView - **DECLARES_PROPERTY** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoView.viewModel (Runtime property descriptor)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__goToShopHandler (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__fillBattleItemModel (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__createConditionModel (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.CrystalsPromoView - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.CrystalsPromoView._CrystalsPromoView__fillBattleTypesByVehicle (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.TransitionType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states.TransitionType - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.TransitionType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.TopScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.crystals_promo.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.crystals_promo.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crystals_promo.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.crystals_promo.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.crystals_promo.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)