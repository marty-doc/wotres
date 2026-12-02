# gui.impl.lobby.tank_setup.ammunition_panel.hangar_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.ammunition_panel.hangar_view
- **Objects:** 350
- **Updated:** 2026-12-02 11:13:20

## Objects

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/ammunition_panel/hangar_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "AmmunitionPanelViewEvent", 
    "BaseAmmunitionPanelView", 
    "EVENT_BUS_SCOPE", 
    "HangarAmmunitionPanelView", 
    "ISettingsCore", 
    "ShellCounterMapping", 
    "TankSetupConstants", 
    "Vehicle", 
    "ViewStatus", 
    "_logger", 
    "dependency", 
    "g_currentVehicle", 
    "g_eventBus", 
    "logging", 
    "showIntro", 
    "wg_async"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.AmmunitionPanelViewEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CLOSE_VIEW", 
    "SECTION_SELECTED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "_BaseAmmunitionPanelView__canChangeVehicle", 
    "_BaseAmmunitionPanelView__itemCacheChanged", 
    "_BaseAmmunitionPanelView__onVehicleChangeStarted", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_ammunitionPanel", 
    "_createAmmunitionPanel", 
    "_currentVehicleChanged", 
    "_finalize", 
    "_getBackportTooltipData", 
    "_getIsDisabled", 
    "_getIsReady", 
    "_hangarSpace", 
    "_initialize", 
    "_itemsCache", 
    "_onDequeued", 
    "_onLoaded", 
    "_onLoading", 
    "_onPanelSectionResized", 
    "_onPanelSectionSelected", 
    "_removeListeners", 
    "_updateView", 
    "_wasVehicleOnLoading", 
    "createContextMenu", 
    "createToolTip", 
    "destroy", 
    "onPanelSectionResized", 
    "onVehicleChanged", 
    "prbDispatcher", 
    "setHangarSwitchAnimState", 
    "setLastSlotAction", 
    "setPrbSwitching", 
    "update", 
    "vehItem", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__canChangeVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__itemCacheChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._createAmmunitionPanel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._currentVehicleChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._getBackportTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._getIsReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onDequeued

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onPanelSectionResized

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onPanelSectionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._updateView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.setHangarSwitchAnimState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.setLastSlotAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.setPrbSwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.vehItem

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_HangarAmmunitionPanelView__onEscKeyDown", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_onChangeSetupIndex", 
    "_onPanelSectionSelected", 
    "_removeListeners", 
    "_settingsCore", 
    "_updateView", 
    "_updateViewModel", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._HangarAmmunitionPanelView__onEscKeyDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._onChangeSetupIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._onPanelSectionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._updateView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore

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

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.TankSetupConstants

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

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.TankSetupConstants"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Crew and Skills, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Hangar and Garage, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view._logger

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

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.showIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._getIsReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.vehItem (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.viewModel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.setPrbSwitching (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__canChangeVehicle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._getBackportTooltipData (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.destroy (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onLoaded (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._finalize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._currentVehicleChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._updateView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onDequeued (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._createAmmunitionPanel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__itemCacheChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onLoading (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._BaseAmmunitionPanelView__onVehicleChangeStarted (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.setHangarSwitchAnimState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onPanelSectionResized (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView.setLastSlotAction (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.BaseAmmunitionPanelView._onPanelSectionSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView - **INHERITS** -> gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._updateView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._HangarAmmunitionPanelView__onEscKeyDown (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._onChangeSetupIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView._onPanelSectionSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.AmmunitionPanelViewEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeDescr (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasTurrets (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.roleLabel (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.radio (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.lastCrew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._getShortInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isGroupReady (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.roleActions (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.consumables (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.settings (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.gun (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.initCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAnchors (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.clanLock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.optDevices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.postProgression (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tags (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._buildCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.searchableUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSelected (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayRent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.miscAttrs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setOutfits (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEvent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPurchased (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.chassis (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.bonuses (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._compare (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.buyPrices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canSell (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isWotPlus (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.turret (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInBattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.lock (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCollectible (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.type (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.engine (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInUnit (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconContour (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.battleBoosters (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.repairCost (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setupLayouts (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getMechanics (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.discountPercentage (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasConsumables (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isScout (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.restorePrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.longUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isXPToTman (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasStyle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.typeUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.clearCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFavorite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconSmall (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasLockMode (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isObserver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.unlockedBy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canTradeIn (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isExternalRent (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isBroken (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.crew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRented (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSecret (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentCompensation (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.name (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.level (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.canTradeOff (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getRentPackage (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isPremium (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.groupIDs (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTelecom (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isUnique (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.health (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.invID (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRentable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasShells (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._getDescriptor (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isFullyElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.modules (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.outfits (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.iconUnique (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.minRentDuration (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.xp (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.shells (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabled (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.mayRestore (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isCrewFull (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._mayPurchase (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAlive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.compactDescr (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.battleAbilities (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isElite (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isSpecial (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.fuelTank (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.fullDescription (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentPackages (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.copyCrew (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.crewIndices (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._sortByType (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.hasCrew (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCustomState (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.modelState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.role (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isModeHidden (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.minRentPrice (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.icon (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.userName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getOutfit (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.installPostProgression (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.shortUserName (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_PROPERTY** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.ShellCounterMapping - **INHERITS** -> __builtin__.dict (Runtime class __bases__)