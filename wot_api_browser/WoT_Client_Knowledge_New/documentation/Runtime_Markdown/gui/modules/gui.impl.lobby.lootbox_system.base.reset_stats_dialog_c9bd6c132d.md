# gui.impl.lobby.lootbox_system.base.reset_stats_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.lootbox_system.base.reset_stats_dialog
- **Objects:** 78
- **Updated:** 2026-12-02 11:12:27

## Objects

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/lootbox_system/base/reset_stats_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ButtonType", 
    "CLOSE_DIALOG_ACTIONS", 
    "DialogButtons", 
    "Dict", 
    "FullScreenDialogBaseView", 
    "ILootBoxSystemController", 
    "MonoButtonTemplate", 
    "MonoDialogTemplateViewModel", 
    "R", 
    "ResetStatsDialog", 
    "ViewSettings", 
    "backport", 
    "dependency", 
    "getTextResource"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ButtonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CUSTOM", 
    "PRIMARY", 
    "SECONDARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ButtonType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ButtonType"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.Dict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.dict", 
    "typing.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.Dict._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.Dict"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "_FullScreenDialogBaseView__event", 
    "_FullScreenDialogBaseView__result", 
    "_FullScreenDialogBaseView__scope", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_setResult", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView._setResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView.stopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getViewModel", 
    "_viewModel", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTION_CANCEL", 
    "ACTION_CLOSE", 
    "ACTION_CONFIRM", 
    "ACTION_ESCAPE", 
    "ACTION_SECONDARY", 
    "ACTION_SPACE", 
    "_initialize", 
    "getBackgroundImage", 
    "getButtons", 
    "getButtonsType", 
    "getContent", 
    "getContentType", 
    "getDimmerAlpha", 
    "getResources", 
    "getResourcesType", 
    "onAction", 
    "setBackgroundImage", 
    "setButtons", 
    "setContent", 
    "setDimmerAlpha", 
    "setResources"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getButtonsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getContentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getDimmerAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getResourcesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setDimmerAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel"
}

**Additional Topics:** Resources and Configuration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "DEFAULT_DIMMER_ALPHA", 
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_ResetStatsDialog__isEventAvailable", 
    "_ResetStatsDialog__lootBoxes", 
    "_ResetStatsDialog__onAvailabilityChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addButton", 
    "_buildButton", 
    "_buildResourcesParams", 
    "_dumpResourcesParams", 
    "_getEvents", 
    "_onAction", 
    "_onLoading", 
    "_setButtons", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._ResetStatsDialog__isEventAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._ResetStatsDialog__onAvailabilityChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._addButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, monoButton)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._buildButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._buildResourcesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._dumpResourcesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._setButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings"
}

### gui.impl.lobby.lootbox_system.base.reset_stats_dialog.getTextResource

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration, Resources and Configuration

## Relationships

- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getButtons (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getResourcesType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getContentType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setDimmerAlpha (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setResources (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getBackgroundImage (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getButtonsType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.setButtons (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoDialogTemplateViewModel.getResources (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.FullScreenDialogBaseView.wait (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ButtonType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ButtonType - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ButtonType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate._getViewModel (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.MonoButtonTemplate.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.Dict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.Dict - **INHERITS** -> typing.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.Dict - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.Dict._gorg (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._ResetStatsDialog__onAvailabilityChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._dumpResourcesParams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._onAction (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._addButton (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._getEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog.VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._ResetStatsDialog__isEventAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._buildButton (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.reset_stats_dialog.ResetStatsDialog._setButtons (Runtime class dictionary)