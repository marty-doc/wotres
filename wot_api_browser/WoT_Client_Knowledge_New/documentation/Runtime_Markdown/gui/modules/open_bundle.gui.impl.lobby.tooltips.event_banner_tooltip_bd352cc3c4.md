# open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip
- **Objects:** 49
- **Updated:** 2026-12-02 11:22:21

## Objects

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

open_bundle/scripts/client/open_bundle/gui/impl/lobby/tooltips/event_banner_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EventBannerTooltip", 
    "EventBannerTooltipModel", 
    "IOpenBundleController", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_EventBannerTooltip__openBundle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBundleType", 
    "getTimeLeft", 
    "setBundleType", 
    "setTimeLeft"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.getBundleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.setBundleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.setTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "bundleIDs", 
    "config", 
    "getBonusPriority", 
    "getBundle", 
    "getBundleTimeLeft", 
    "getCellBonusInfo", 
    "getReceivedCells", 
    "isAllBundleCellsReceived", 
    "isBonusVisible", 
    "isBundleActive", 
    "isEnabled", 
    "isRandomPrb", 
    "isRareCell", 
    "isUnicNotificationCell", 
    "onSettingsChanged", 
    "onStatusChanged", 
    "selectRandomBattle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.bundleIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Resources and Configuration

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getBonusPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getBundle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getBundleTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getCellBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getReceivedCells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isAllBundleCellsReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isBonusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isBundleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isRandomPrb

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isRareCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isUnicNotificationCell

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bundleID, cellName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Social Features and Communication

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.selectRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Events and Handlers

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, Resources and Configuration

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Resources and Configuration

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Store and Purchases

### open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Resources and Configuration, Store and Purchases

## Relationships

- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getBundleTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isBonusVisible (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.selectRandomBattle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.bundleIDs (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isBundleActive (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isRandomPrb (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getBonusPriority (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isEnabled (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isAllBundleCellsReceived (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getReceivedCells (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getCellBonusInfo (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isUnicNotificationCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.isRareCell (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.config (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.IOpenBundleController.getBundle (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltip.viewModel (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.getTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.setTimeLeft (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel._initialize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.getBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.EventBannerTooltipModel.setBundleType (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.clear (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.flags (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.proxy (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings - **DECLARES_PROPERTY** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewSettings.model (Runtime property descriptor)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._finalize (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl - **DECLARES_METHOD** -> open_bundle.gui.impl.lobby.tooltips.event_banner_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)