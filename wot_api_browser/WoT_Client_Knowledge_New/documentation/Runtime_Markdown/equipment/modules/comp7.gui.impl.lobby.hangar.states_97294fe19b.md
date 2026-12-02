# comp7.gui.impl.lobby.hangar.states

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.impl.lobby.hangar.states
- **Objects:** 323
- **Updated:** 2026-12-02 10:58:18

## Objects

### comp7.gui.impl.lobby.hangar.states

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/hangar/states.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 74, 
  "attribute_names": [
    "COMP7_HANGAR_ALIASES", 
    "Comp7AllVehiclesState", 
    "Comp7EasyTankEquipState", 
    "Comp7EquipmentLoadoutState", 
    "Comp7HangarState", 
    "Comp7IntroScreen", 
    "Comp7IntroState", 
    "Comp7LoadoutState", 
    "Comp7MetaLeaderboardState", 
    "Comp7MetaProgressionState", 
    "Comp7MetaQualificationState", 
    "Comp7MetaRankRewardsState", 
    "Comp7MetaShopState", 
    "Comp7MetaState", 
    "Comp7MetaWeeklyQuestsState", 
    "Comp7MetaYearlyRewardsState", 
    "Comp7MetaYearlyStatisticsState", 
    "Comp7ModeState", 
    "Comp7NoVehiclesScreen", 
    "Comp7NoVehiclesState", 
    "Comp7OLSState", 
    "Comp7PrimeTimeState", 
    "Comp7RootHangarState", 
    "Comp7ShellsLoadoutState", 
    "Comp7StylePreviewState", 
    "Comp7VehiclePreviewState", 
    "Comp7WCIState", 
    "EasyTankEquipState", 
    "GuiImplViewLobbyState", 
    "HangarState", 
    "HijackTransition", 
    "IAppLoader", 
    "IComp7Controller", 
    "IGuiLoader", 
    "IMetaTabState", 
    "LobbyState", 
    "LobbyStateDescription", 
    "LobbyStateFlags", 
    "MetaRootView", 
    "MetaRootViews", 
    "OlsView", 
    "R", 
    "SFViewLobbyState", 
    "ScopeTemplates", 
    "ShopState", 
    "StateFlags", 
    "SubScopeSubLayerState", 
    "ViewKey", 
    "WciView", 
    "WeakMethodProxy", 
    "_", 
    "_Comp7LoadoutConfirmStatePrototype", 
    "_LoadoutConfirmStatePrototype", 
    "_logger", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "generateBasicLoadoutStateClasses", 
    "generateEasyTankEquipStates", 
    "logging", 
    "metaStateNavigationButtons", 
    "registerStates", 
    "registerTransitions", 
    "showComp7InfoPage", 
    "showComp7WhatsNewScreen", 
    "showOlsInfoPage", 
    "showWciInfoPage", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.COMP7_HANGAR_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "COMP7_BATTLE_RESULTS", 
    "COMP7_CONFIGURABLE_VEHICLE_PREVIEW", 
    "COMP7_LOBBY_HANGAR", 
    "COMP7_OLS_ENTRY_POINT", 
    "COMP7_PRIME_TIME_ALIAS", 
    "COMP7_STYLE_PREVIEW", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_WCI_ENTRY_POINT"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7EasyTankEquipState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7EasyTankEquipState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7EasyTankEquipState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7EquipmentLoadoutState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7EquipmentLoadoutState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7EquipmentLoadoutState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7HangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Comp7HangarState__appLoader", 
    "_Comp7HangarState__getView", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7HangarState._Comp7HangarState__getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7HangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7HangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_Comp7IntroScreen__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_modeController", 
    "_modelClazz", 
    "_onLoaded", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_updateData", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.intro_screen.IntroScreen"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._calendarDayTooltipID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._modelClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._seasonNameClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._yearStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7IntroState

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7IntroState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7IntroState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7IntroState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState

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
    "gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7MetaRankRewardsState__getView", 
    "_Comp7MetaRankRewardsState__guiLoader", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState._Comp7MetaRankRewardsState__getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7MetaShopState__getView", 
    "_Comp7MetaShopState__guiLoader", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState._Comp7MetaShopState__getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Comp7MetaState__comp7Controller", 
    "_Comp7MetaState__onQualificationUpdated", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_hijackQualificationCondition", 
    "_onEntered", 
    "_onExited", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.GuiImplViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState._Comp7MetaState__onQualificationUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState._hijackQualificationCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "compareParams", 
    "getNavigationDescription", 
    "registerTransitions", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState"
}

**Additional Topics:** User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "getNavigationDescription", 
    "tabId"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState", 
    "comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState"
  ]
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState"
}

**Additional Topics:** Statistics and Analytics, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7ModeState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "STATE_ID", 
    "_Comp7ModeState__comp7Controller", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_hijackTransitionCondition", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7ModeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7ModeState"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7ModeState._hijackTransitionCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7ModeState"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7ModeState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7ModeState"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7ModeState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7ModeState"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7NoVehiclesScreen__comp7Controller", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_calendarDayTooltipID", 
    "_errorReasonClazz", 
    "_modeController", 
    "_modelClazz", 
    "_seasonNameClazz", 
    "_seasonStateClazz", 
    "_yearStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._calendarDayTooltipID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._errorReasonClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Entities and Components, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._modelClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._seasonNameClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._yearStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState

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

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7OLSState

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7OLSState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7OLSState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7OLSState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7OLSState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7OLSState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7OLSState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState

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
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7ShellsLoadoutState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype"
  ]
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7ShellsLoadoutState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7ShellsLoadoutState"
}

**Additional Topics:** Ballistics and Shells, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState"
}

**Additional Topics:** User Interface, Vehicle Customization, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState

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
    "getNavigationDescription"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.Comp7WCIState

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7WCIState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7WCIState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7WCIState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7WCIState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.Comp7WCIState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.Comp7WCIState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.EasyTankEquipState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.EasyTankEquipState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.EasyTankEquipState"
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._focusView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, view, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.HangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.HangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.HangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.HangarState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.HijackTransition

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Node__counter", 
    "execute", 
    "getPriority"
  ], 
  "bases": [
    "gui.lobby_state_machine.transitions.GuardTransition"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.HijackTransition.execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.HijackTransition"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.HijackTransition.getPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.HijackTransition"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, User Interface

### comp7.gui.impl.lobby.hangar.states.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.hangar.states.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Resources and Configuration

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Progression and Economy

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, User Interface

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Social Features and Communication

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IComp7Controller"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.IGuiLoader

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

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Resources and Configuration

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

**Additional Topics:** Crew and Skills, User Interface, Hangar and Garage, Logging and Diagnostics

### comp7.gui.impl.lobby.hangar.states.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IGuiLoader"
}

**Additional Topics:** User Interface, Crew and Skills, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.hangar.states.IMetaTabState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "tabId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.IMetaTabState.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.IMetaTabState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__onWindowStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueWindowId, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage, Platform and System Integration

### comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__shouldDisposeView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__subscribeToWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__unsubscribeFromWindowChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState._onViewExternallyDestroyed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Damage and Destruction, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.addGuardTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.addNavigationTransition

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.compareParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params, otherParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.getBackNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.getMachine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.getViewKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.goBack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.goTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.makeTransition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, transitionType, record)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.parentOf

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, childStateCls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyStateDescription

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyStateDescription.Info

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.LobbyStateDescription"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.LobbyStateFlags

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "_COMMON_SOUND_SPACE", 
    "_MetaRootView__addListeners", 
    "_MetaRootView__clearPages", 
    "_MetaRootView__comp7Controller", 
    "_MetaRootView__comp7ShopController", 
    "_MetaRootView__currentPage", 
    "_MetaRootView__guiLoader", 
    "_MetaRootView__initPages", 
    "_MetaRootView__offersProvider", 
    "_MetaRootView__onClose", 
    "_MetaRootView__onLoadingParams", 
    "_MetaRootView__onOfflineStatusUpdated", 
    "_MetaRootView__onScheduleUpdated", 
    "_MetaRootView__onShopDataUpdated", 
    "_MetaRootView__onShopStateChanged", 
    "_MetaRootView__onSideBarTabChanged", 
    "_MetaRootView__onStatusUpdated", 
    "_MetaRootView__onViewStatusChanged", 
    "_MetaRootView__pages", 
    "_MetaRootView__products", 
    "_MetaRootView__removeListeners", 
    "_MetaRootView__tabId", 
    "_MetaRootView__updateTabs", 
    "_MetaRootView__updateWeeklyQuestsClaimRewardsModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "createContextMenu", 
    "createToolTip", 
    "createToolTipContent", 
    "getPageById", 
    "isObservingState", 
    "onEnterState", 
    "switchPage", 
    "tabId", 
    "updateTabNotifications", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "frameworks_common.state_machine.observers.BaseStateObserver"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__clearPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__currentPage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__initPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onOfflineStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onScheduleUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage, Timers and Scheduling

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onShopDataUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onShopStateChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onSideBarTabChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onStatusUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onViewStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewID, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Events and Handlers, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__updateTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__updateWeeklyQuestsClaimRewardsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage, Missions and Objectives

### comp7.gui.impl.lobby.hangar.states.MetaRootView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.hangar.states.MetaRootView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView.getPageById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView.isObservingState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView.onEnterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView.switchPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabId, **params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView.tabId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootView.updateTabNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### comp7.gui.impl.lobby.hangar.states.MetaRootView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootView"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.MetaRootViews._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.hangar.states.MetaRootViews"
}

**Additional Topics:** User Interface, Hangar and Garage, Localization and Text

### comp7.gui.impl.lobby.hangar.states.OlsView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_MATCH_ROUND_TO_MATCH_STAGE", 
    "_TOURNAMENT_TYPE", 
    "_TOURNAMENT_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onGoToTokenStore"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.OlsView._onGoToTokenStore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.OlsView"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.R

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

### comp7.gui.impl.lobby.hangar.states.SFViewLobbyState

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.SFViewLobbyState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.SFViewLobbyState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.SFViewLobbyState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.ShopState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getViewLoadCtx", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "registerTransitions", 
    "serializeParams"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.ShopState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.ShopState._getViewLoadCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.ShopState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.ShopState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.ShopState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.ShopState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.ShopState.serializeParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.ShopState"
}

**Additional Topics:** User Interface, Hangar and Garage, Store and Purchases

### comp7.gui.impl.lobby.hangar.states.StateFlags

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.ViewKey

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

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.WciView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_MATCH_ROUND_TO_MATCH_STAGE", 
    "_TOURNAMENT_TYPE", 
    "_TOURNAMENT_VIEW", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.WeakMethodProxy

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states._

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState", 
    "gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states._._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states._"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states._Comp7LoadoutConfirmStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "STATE_ID"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LoadoutConfirmStatePrototype__forwardEvent", 
    "_LoadoutConfirmStatePrototype__loadoutController", 
    "_onEntered", 
    "_onExited", 
    "getNavigationDescription", 
    "waitForResult"
  ], 
  "bases": [
    "gui.lobby_state_machine.states.LobbyState"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** Events and Handlers, User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.getNavigationDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.waitForResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype"
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** User Interface, Hangar and Garage, Logging and Diagnostics

### comp7.gui.impl.lobby.hangar.states.generateBasicLoadoutStateClasses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.generateEasyTankEquipStates

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Vehicles

### comp7.gui.impl.lobby.hangar.states.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.showComp7InfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.showComp7WhatsNewScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.showOlsInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### comp7.gui.impl.lobby.hangar.states.showWciInfoPage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- comp7.gui.impl.lobby.hangar.states._ - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states._ - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._ConsumablesLoadoutStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states._ - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states._._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState - **INHERITS** -> comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaQualificationState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.WciView - **INHERITS** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7VehiclePreviewState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7WCIState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7WCIState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7WCIState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7WCIState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7WCIState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7WCIState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7WCIState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.OlsView - **INHERITS** -> comp7.gui.impl.lobby.tournaments.tournament_view.TournamentView (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.OlsView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.OlsView._onGoToTokenStore (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IMetaTabState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.IMetaTabState - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IMetaTabState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState - **INHERITS** -> comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.compareParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyRewardsState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyStateFlags - **INHERITS** -> frameworks_common.state_machine.states.StateFlags (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._focusView (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.GuiImplViewLobbyState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7StylePreviewState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen - **INHERITS** -> comp7_core.gui.impl.lobby.no_vehicles_screen.NoVehiclesScreen (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._seasonNameClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._yearStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._modelClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7NoVehiclesScreen._errorReasonClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.ShopState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.ShopState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.ShopState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ShopState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.ShopState.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ShopState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.ShopState._getViewLoadCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ShopState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.ShopState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ShopState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.ShopState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ShopState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.ShopState._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ShopState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.ShopState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7HangarState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7HangarState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7HangarState._Comp7HangarState__getView (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7HangarState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7HangarState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7HangarState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7HangarState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState - **INHERITS** -> comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaLeaderboardState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState - **INHERITS** -> comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaYearlyStatisticsState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen - **INHERITS** -> comp7_core.gui.impl.lobby.intro_screen.IntroScreen (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._modelClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._seasonNameClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._calendarDayTooltipID (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._updateData (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._yearStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7IntroScreen._onLoaded (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7PrimeTimeState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.HangarState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.HangarState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.HangarState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.HangarState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.HangarState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.HangarState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.HangarState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **INHERITS** -> frameworks_common.state_machine.observers.BaseStateObserver (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onViewStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__initPages (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.MetaRootView.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onScheduleUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView.getPageById (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onShopDataUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__updateTabs (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onOfflineStatusUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__clearPages (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView.isObservingState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__currentPage (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__updateWeeklyQuestsClaimRewardsModel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.MetaRootView.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView.onEnterState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__addListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView.switchPage (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView.createContextMenu (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onClose (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView.updateTabNotifications (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onSideBarTabChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__removeListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootView._MetaRootView__onShopStateChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.SubScopeSubLayerState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.HijackTransition - **INHERITS** -> gui.lobby_state_machine.transitions.GuardTransition (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.HijackTransition - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.HijackTransition.execute (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.HijackTransition - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.HijackTransition.getPriority (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._LoadoutStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7LoadoutState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7OLSState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7OLSState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7OLSState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7OLSState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7OLSState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7OLSState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7OLSState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.ViewKey - **INHERITS** -> gui.Scaleform.framework.entities.View._ViewKey (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7IntroState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7IntroState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7IntroState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.MetaRootViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.MetaRootViews - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.MetaRootViews._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states - **IMPORTS** -> gui.Scaleform.framework.ScopeTemplates (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState - **INHERITS** -> comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaWeeklyQuestsState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState - **INHERITS** -> gui.lobby_state_machine.states.GuiImplViewLobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaState._Comp7MetaState__onQualificationUpdated (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaState._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaState._hijackQualificationCondition (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **INHERITS** -> frameworks_common.state_machine.states.State (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.getMachine (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.makeTransition (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.getViewKey (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__shouldDisposeView (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__subscribeToWindowChanges (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__unsubscribeFromWindowChanges (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.compareParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.getBackNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.goTo (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.goBack (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.addGuardTransition (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState._onViewExternallyDestroyed (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.addNavigationTransition (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState._LobbyState__onWindowStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState.parentOf (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IGuiLoader.entitiesFactory (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IGuiLoader.scale (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IGuiLoader.resourceManager (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IGuiLoader.uiLogger (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IGuiLoader.formatters (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IGuiLoader.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IGuiLoader.init (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IGuiLoader.layoutManager (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IGuiLoader.windowsManager (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IGuiLoader.systemLocale (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IGuiLoader.tutorial (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7RootHangarState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.WeakMethodProxy - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._LoadoutConfirmStatePrototype__forwardEvent (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype.waitForResult (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onExited (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states._LoadoutConfirmStatePrototype._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states._Comp7LoadoutConfirmStatePrototype - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._LoadoutConfirmStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states - **IMPORTS** -> logging (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.states.Comp7EasyTankEquipState - **INHERITS** -> gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7EasyTankEquipState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7EasyTankEquipState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.COMP7_HANGAR_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7ShellsLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7ShellsLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._ShellsLoadoutStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7ShellsLoadoutState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7ShellsLoadoutState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.EasyTankEquipState - **INHERITS** -> gui.impl.lobby.hangar.easy_tank_equip_state.EasyTankEquipStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.EasyTankEquipState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.EasyTankEquipState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7AllVehiclesState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.SFViewLobbyState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.SFViewLobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.SFViewLobbyState._getViewLoadCtx (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.SFViewLobbyState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.SFViewLobbyState._onEntered (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState - **INHERITS** -> comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaShopState._Comp7MetaShopState__getView (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.hangar.states.Comp7ModeState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7ModeState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7ModeState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7ModeState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7ModeState.registerStates (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7ModeState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7ModeState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7ModeState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7ModeState._hijackTransitionCondition (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.IComp7Controller.isBanned (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState - **INHERITS** -> comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaProgressionState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState - **INHERITS** -> gui.lobby_state_machine.states.LobbyState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState - **INHERITS** -> comp7.gui.impl.lobby.hangar.meta_tab_state.IMetaTabState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.tabId (Runtime property descriptor)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.getNavigationDescription (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.serializeParams (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState._Comp7MetaRankRewardsState__getView (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState.registerTransitions (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7MetaRankRewardsState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.changeSpace (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.getWaitingWorker (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.createBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.switchAccountEntity (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.attachCursor (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.getAppStateID (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.createLobby (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.detachCursor (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.showLobby (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.getSpaceID (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.syncCursor (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.destroyLobby (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.getDefBattleApp (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.init (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.getApp (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.handleKey (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.IAppLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.IAppLoader.destroyBattle (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.Comp7EquipmentLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states.GeneratedLoadoutSectionState (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7EquipmentLoadoutState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._EquipmentLoadoutStatePrototype (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.Comp7EquipmentLoadoutState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.Comp7EquipmentLoadoutState._PARENT_CLS (Runtime class dictionary)
- comp7.gui.impl.lobby.hangar.states.LobbyStateDescription - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.hangar.states.LobbyStateDescription - **DECLARES_METHOD** -> comp7.gui.impl.lobby.hangar.states.LobbyStateDescription.Info (Runtime class dictionary)