# gui.impl.lobby.daily_experience.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.daily_experience.states
- **Objects:** 35
- **Updated:** 2026-12-02 11:11:44

## Objects

### gui.impl.lobby.daily_experience.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/daily_experience/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "DailyExperienceState", 
    "DailyExperienceView", 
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

### gui.impl.lobby.daily_experience.states.DailyExperienceState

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

### gui.impl.lobby.daily_experience.states.DailyExperienceState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.DailyExperienceState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.DailyExperienceView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "_DailyExperienceView__gameSession", 
    "_DailyExperienceView__itemsCache", 
    "_DailyExperienceView__lobbyContext", 
    "_DailyExperienceView__onClose", 
    "_DailyExperienceView__onServerSettingsChange", 
    "_DailyExperienceView__onWotPlusChange", 
    "_DailyExperienceView__onWotPlusDetailsBtnClick", 
    "_DailyExperienceView__onWotPlusSubscribeBtnClick", 
    "_DailyExperienceView__onWotPremiumDetailsBtnClick", 
    "_DailyExperienceView__onWotPremiumUpgradeBtnClick", 
    "_DailyExperienceView__updateViewModel", 
    "_DailyExperienceView__wotPlusController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getCallbacks", 
    "_getEvents", 
    "_initialize", 
    "_onConfigModelUpdated", 
    "_onPremiumNotify", 
    "_onStatsUpdated", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Client-Server Communication, Progression and Economy, Resources and Configuration

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPlusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPlusDetailsBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPlusSubscribeBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPremiumDetailsBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPremiumUpgradeBtnClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.daily_experience.states.DailyExperienceView._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Client-Server Communication, Events and Handlers, Progression and Economy

### gui.impl.lobby.daily_experience.states.DailyExperienceView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy

### gui.impl.lobby.daily_experience.states.DailyExperienceView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.DailyExperienceView._onConfigModelUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, gpKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy, Resources and Configuration

### gui.impl.lobby.daily_experience.states.DailyExperienceView._onPremiumNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Events and Handlers, Progression and Economy, Store and Purchases

### gui.impl.lobby.daily_experience.states.DailyExperienceView._onStatsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.DailyExperienceView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.daily_experience.states.DailyExperienceView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Progression and Economy

### gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState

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

### gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.LobbyStateDescription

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

### gui.impl.lobby.daily_experience.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.LobbyStateDescription"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.R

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

### gui.impl.lobby.daily_experience.states.SubScopeTopLayerState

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

### gui.impl.lobby.daily_experience.states.SubScopeTopLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.SubScopeTopLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.SubScopeTopLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.SubScopeTopLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.SubScopeTopLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.daily_experience.states.SubScopeTopLayerState"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.ViewKey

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

### gui.impl.lobby.daily_experience.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.daily_experience.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.impl.lobby.daily_experience.states.SubScopeTopLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.daily_experience.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.SubScopeTopLayerState.registerStates (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.SubScopeTopLayerState.registerTransitions (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.SubScopeTopLayerState - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.SubScopeTopLayerState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_PROPERTY** -> gui.impl.lobby.daily_experience.states.DailyExperienceView.viewModel (Runtime property descriptor)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPlusDetailsBtnClick (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPremiumUpgradeBtnClick (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._getEvents (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPlusChange (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onServerSettingsChange (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPlusSubscribeBtnClick (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._onPremiumNotify (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._initialize (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__updateViewModel (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._onStatsUpdated (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._onConfigModelUpdated (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onClose (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceView - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceView._DailyExperienceView__onWotPremiumDetailsBtnClick (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- gui.impl.lobby.daily_experience.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.daily_experience.states.DailyExperienceState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- gui.impl.lobby.daily_experience.states.DailyExperienceState - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceState._PARENT_CLS (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.DailyExperienceState - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.DailyExperienceState.getNavigationDescription (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.daily_experience.states.LobbyStateDescription - **DECLARES_METHOD** -> gui.impl.lobby.daily_experience.states.LobbyStateDescription.Info (Runtime class dictionary)
- gui.impl.lobby.daily_experience.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)