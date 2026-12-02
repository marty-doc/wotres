# gui.Scaleform.daapi.view.lobby.vehicle_preview.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.vehicle_preview.states
- **Objects:** 89
- **Updated:** 2026-12-02 11:02:34

## Objects

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/vehicle_preview/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "ConfigurableVehiclePreviewState", 
    "HeroTankPreviewState", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "MarathonVehiclePreviewState", 
    "OfferGiftVehiclePreviewState", 
    "R", 
    "RentalVehiclePreviewState", 
    "ShowcaseStyleBuyingPreviewState", 
    "StateFlags", 
    "StyleBuyingPreviewState", 
    "StylePreviewState", 
    "StyleProgressionPreviewState", 
    "SubScopeSubLayerState", 
    "TradeInVehiclePreviewState", 
    "VIEW_ALIAS", 
    "VehiclePreviewState", 
    "VehiclePreviewStateWithTopPanel", 
    "ViewKey", 
    "ViewLobbyState", 
    "_StylePreviewStateProto", 
    "_VehiclePreviewStateProto", 
    "absolute_import", 
    "backport", 
    "registerStates", 
    "registerTransitions"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ConfigurableVehiclePreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ConfigurableVehiclePreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ConfigurableVehiclePreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ConfigurableVehiclePreviewState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ConfigurableVehiclePreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState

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
    "_getViewLoadCtx", 
    "_prepareCamera"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
  ]
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState._prepareCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_LobbyState__onWindowStatusChanged", 
    "_LobbyState__shouldDisposeView", 
    "_LobbyState__subscribeToWindowChanges", 
    "_LobbyState__unsubscribeFromWindowChanges", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onViewExternallyDestroyed", 
    "addGuardTransition", 
    "addNavigationTransition", 
    "compareParams", 
    "getBackNavigationDescription", 
    "getMachine", 
    "getNavigationDescription", 
    "getViewKey", 
    "goBack", 
    "goTo", 
    "makeTransition", 
    "parentOf", 
    "registerStates", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.State"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyStateDescription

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyStateDescription"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyStateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "HANGAR", 
    "MAX", 
    "POST_BATTLE_RESULTS"
  ], 
  "bases": [
    "frameworks_common.state_machine.states.StateFlags"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.MarathonVehiclePreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.MarathonVehiclePreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.MarathonVehiclePreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.MarathonVehiclePreviewState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.MarathonVehiclePreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.OfferGiftVehiclePreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.OfferGiftVehiclePreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.OfferGiftVehiclePreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.OfferGiftVehiclePreviewState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.OfferGiftVehiclePreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.RentalVehiclePreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.RentalVehiclePreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.RentalVehiclePreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ShowcaseStyleBuyingPreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ShowcaseStyleBuyingPreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ShowcaseStyleBuyingPreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ShowcaseStyleBuyingPreviewState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ShowcaseStyleBuyingPreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleBuyingPreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleBuyingPreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleBuyingPreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleBuyingPreviewState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleBuyingPreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StylePreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StylePreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StylePreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleProgressionPreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleProgressionPreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleProgressionPreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleProgressionPreviewState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleProgressionPreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.TradeInVehiclePreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.TradeInVehiclePreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.TradeInVehiclePreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ViewKey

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

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ViewLobbyState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ViewLobbyState"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "_prepareCamera", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto._prepareCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "_prepareCamera", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto._prepareCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto"
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.vehicle_preview.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.MarathonVehiclePreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.MarathonVehiclePreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.MarathonVehiclePreviewState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.MarathonVehiclePreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.MarathonVehiclePreviewState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.HeroTankPreviewState._prepareCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewStateWithTopPanel._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.getMachine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.makeTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.getViewKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.compareParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.goTo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.goBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.addGuardTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState.parentOf (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ViewLobbyState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ViewLobbyState._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.OfferGiftVehiclePreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.OfferGiftVehiclePreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.OfferGiftVehiclePreviewState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.OfferGiftVehiclePreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.OfferGiftVehiclePreviewState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ConfigurableVehiclePreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ConfigurableVehiclePreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ConfigurableVehiclePreviewState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ConfigurableVehiclePreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ConfigurableVehiclePreviewState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto._prepareCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.RentalVehiclePreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.RentalVehiclePreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.RentalVehiclePreviewState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StylePreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StylePreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StylePreviewState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleBuyingPreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleBuyingPreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleBuyingPreviewState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleBuyingPreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleBuyingPreviewState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ShowcaseStyleBuyingPreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ShowcaseStyleBuyingPreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ShowcaseStyleBuyingPreviewState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ShowcaseStyleBuyingPreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ShowcaseStyleBuyingPreviewState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.VehiclePreviewState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.TradeInVehiclePreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._VehiclePreviewStateProto (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.TradeInVehiclePreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.TradeInVehiclePreviewState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto.getNavigationDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto.serializeParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto.registerTransitions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto._onExited (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto._onEntered (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto._prepareCamera (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleProgressionPreviewState - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states._StylePreviewStateProto (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleProgressionPreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleProgressionPreviewState._getViewLoadCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleProgressionPreviewState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.StyleProgressionPreviewState._PARENT_CLS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.vehicle_preview.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)