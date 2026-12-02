# gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel
- **Objects:** 350
- **Updated:** 2026-12-02 11:01:25

## Objects

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/hangar/ammunition_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "AmmunitionPanel", 
    "AmmunitionPanelMeta", 
    "BuyAndInstallConsumables", 
    "BuyAndInstallShells", 
    "CustomizationAmmunitionPanelLogger", 
    "CustomizationButtons", 
    "CustomizationTabs", 
    "CustomizationViewKeys", 
    "ICustomizationService", 
    "IGlobalListener", 
    "IItemsCache", 
    "ILimitedUIController", 
    "ISettingsCore", 
    "ItemsActionsFactory", 
    "LUI_RULES", 
    "NeedRepair", 
    "NeedRepairMainContent", 
    "OnceOnlyHints", 
    "R", 
    "ROLE_TYPE", 
    "Vehicle", 
    "VehicleAutoFillLayoutAction", 
    "VehicleRepairAction", 
    "absolute_import", 
    "adisp_async", 
    "adisp_process", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "g_playerEvents", 
    "getItemTypesAvailableForVehicle", 
    "getRoleMessage", 
    "getVehicleConsumablesLayoutPrice", 
    "getVehicleShellsLayoutPrice", 
    "int2roman", 
    "makeHtmlString", 
    "renewableSubscriptionsConfigSchema", 
    "shared_events"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationAmmunitionPanelLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "uilogging.customization_3d_objects.logger.CustomizationMetricsLogger", 
    "uilogging.customization_3d_objects.logger._TutorialMixin"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationViewKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ATTACHMENTS_VIDEO", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_HANGAR_3D_SCENE", 
    "CUSTOMIZATION_RARITY_REWARD_VIEW", 
    "EXTERIOR", 
    "HANGAR", 
    "VEHICLES_LIST", 
    "VEHICLE_CAROUSEL", 
    "VEHICLE_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationViewKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationViewKeys"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onPrbEntitySwitched", 
    "onPrbEntitySwitching", 
    "startGlobalListening", 
    "stopGlobalListening"
  ], 
  "bases": [
    "gui.prb_control.entities.base.legacy.listener.ILegacyListener", 
    "gui.prb_control.entities.base.unit.listener.IUnitListener", 
    "gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener", 
    "gui.prb_control.entities.base.unit.listener.IStrongholdListener", 
    "gui.prb_control.entities.base.listener.IPrbListener"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.onPrbEntitySwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.onPrbEntitySwitching

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.startGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.stopGlobalListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_NeedRepair__calculateRepairPercentage", 
    "_NeedRepair__getPrice", 
    "_NeedRepair__repairClazz", 
    "_NeedRepair__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buyContent", 
    "_exchangeComplete", 
    "_finalize", 
    "_initialize", 
    "_mainContent", 
    "_onAccept", 
    "_onCancel", 
    "_onInventoryResync", 
    "_onLoading", 
    "_stateToContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._NeedRepair__calculateRepairPercentage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._NeedRepair__getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._exchangeComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onInventoryResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._stateToContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.R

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle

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

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_action", 
    "_confirm"
  ], 
  "bases": [
    "gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction"
  ]
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction._action

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction._confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.g_playerEvents

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 83, 
  "attribute_names": [
    {
      "name": "onPlayerEntityChangeCanceled", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountGlobalRatingChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerStatsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleLockChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEmptyBattleHintsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoined", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleRosterReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onObservedByEnemy", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountComponentsSynced", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleLeft", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onHideBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onInventoryResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onNotification", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromArena", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCollectPrebattleInvites", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleJoinFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarObserverVehicleChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationAccepted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromUnitsQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoadingMilestoneReached", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarReady", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleBecomeElite", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountShowGUI", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowBattleHint", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsError", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTracerReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onOffersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUILoggingStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesStatus", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlatformBlueprintsConvertSaleLimits", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventNotificationsChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarVehicleLeaveWorld", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onGuiCacheSyncCompleted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickWhileLoginReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResyncStarted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "crosshairPanelInitialized", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onStatsResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onSightPointerEnemySpotted", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onTeamChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromPrebattle", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onLoginQueueNumberReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPlayerEntityChanging", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattlesListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEnqueueFailure", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onIGRTypeChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAccountBecomeNonPlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaPeriodChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRenewableSubscriptionStatusChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onRoundFinished", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onVehicleEntityCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDossiersResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrbDispatcherCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "isPlayerEntityChanging", 
      "type": "__builtin__.bool"
    }, 
    {
      "name": "onClientUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onCenterIsLongDisconnected", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onQueueInfoReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDequeued", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaListReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onEventsDataChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onConfigModelUpdated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onArenaCreated", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPMLocksChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleAutoInvitesChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onWeeklyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClanMembersListChanged", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onDailyQuestsInfoChange", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onBattleResultsReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayEntering", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShopResync", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onShowDevelopmentInfo", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onUpdateSpecBattlesWindow", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onServerReplayExiting", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onAvatarBecomePlayer", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onKickedFromQueue", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onClientSynchronize", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPeripheryRoutingGroupReceived", 
      "type": "Event.SafeEvent"
    }, 
    {
      "name": "onPrebattleInvitationsChanged", 
      "type": "Event.SafeEvent"
    }
  ], 
  "class": "PlayerEvents._PlayerEvents"
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.getItemTypesAvailableForVehicle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.renewableSubscriptionsConfigSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "renewable_subscription_common.schema._SubscriptionFeaturesSchema"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationAmmunitionPanelLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationAmmunitionPanelLogger - **INHERITS** -> uilogging.customization_3d_objects.logger._TutorialMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair - **INHERITS** -> gui.impl.lobby.dialogs.buy_and_exchange.BuyAndExchange (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._stateToContent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._finalize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._NeedRepair__getPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onAccept (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._initialize (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._NeedRepair__calculateRepairPercentage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair.viewModel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._exchangeComplete (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onInventoryResync (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepair._onCancel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction._confirm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleRepairAction._action (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationViewKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationViewKeys - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationViewKeys._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isInited (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.version (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel - **EXPOSES_RUNTIME_INSTANCE** -> PlayerEvents._PlayerEvents (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.legacy.listener.ILegacyListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IUnitListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.pre_queue.listener.IPreQueueListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.unit.listener.IStrongholdListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener - **INHERITS** -> gui.prb_control.entities.base.listener.IPrbListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.startGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.stopGlobalListening (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.onPrbEntitySwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IGlobalListener.onPrbEntitySwitching (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel - **EXPOSES_RUNTIME_INSTANCE** -> renewable_subscription_common.schema._SubscriptionFeaturesSchema (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction - **INHERITS** -> gui.shared.gui_items.items_actions.actions.IGUIItemAction (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction.doAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.VehicleAutoFillLayoutAction._showResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.showRepairDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.as_setCustomizationBtnCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.toRentContinue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.showEasyTankEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.as_highlightEasyTankEquipS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.as_updateVehicleStatusS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.showChangeNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.as_setMaintenanceWarningStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanelMeta.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationButtons - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationButtons._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallConsumables - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AmmunitionBuyAndInstall (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallConsumables - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallConsumables._action (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells - **INHERITS** -> gui.shared.gui_items.items_actions.actions.AsyncGUIItemAction (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells._confirm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.BuyAndInstallShells._action (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **INHERITS** -> gui.Scaleform.daapi.view.meta.AmmunitionPanelMeta.AmmunitionPanelMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **INHERITS** -> gui.prb_control.entities.listener.IGlobalListener (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__updateMaintenanceWarning (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__filterAvailableCustomizations (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__tryAutoResupplyConsumables (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__moneyUpdateCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showEasyTankEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__highlightEasyTankEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__tryAutoResupplyShells (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showRepairDialog (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__applyCustomizationNewCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__inventoryUpdateCallBack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.toRentContinue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showModuleInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._onConfigModelUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel.showChangeNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.AmmunitionPanel._AmmunitionPanel__tryAutoResupplyShellsAndConsumables (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.OnceOnlyHints - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.CustomizationTabs - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent.onLoading (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.hangar.ammunition_panel.NeedRepairMainContent.update (Runtime class dictionary)