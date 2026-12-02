# gui.impl.lobby.tooltips.rest_bonus_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tooltips.rest_bonus_tooltip
- **Objects:** 52
- **Updated:** 2026-12-02 11:13:41

## Objects

### gui.impl.lobby.tooltips.rest_bonus_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tooltips/rest_bonus_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "IItemsCache", 
    "IRestBonusController", 
    "R", 
    "RestBonusTooltip", 
    "RestBonusTooltipModel", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency", 
    "time_utils"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "dailyXPFactor", 
    "getActualXPFactor", 
    "getDailyResetTime", 
    "getRestBonusExpiryTime", 
    "getXpFactor", 
    "hasActiveBattleQuest", 
    "isRestBonusQuestID", 
    "onUpdated", 
    "restBonusQuests"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getActualXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getDailyResetTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getRestBonusExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getXpFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.hasActiveBattleQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.isRestBonusQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.restBonusQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.tooltips.rest_bonus_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_RestBonusTooltip__itemsCache", 
    "_RestBonusTooltip__restBonusController", 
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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getEndTimestamp", 
    "getMultiplier", 
    "getResetTimestamp", 
    "setEndTimestamp", 
    "setMultiplier", 
    "setResetTimestamp"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.getEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.getMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.getResetTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.setEndTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.setMultiplier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.setResetTimestamp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getRestBonusExpiryTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.restBonusQuests (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getActualXPFactor (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getDailyResetTime (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.dailyXPFactor (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.getXpFactor (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.hasActiveBattleQuest (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IRestBonusController.isRestBonusQuestID (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.getResetTimestamp (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.setResetTimestamp (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.setMultiplier (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.getMultiplier (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.getEndTimestamp (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.RestBonusTooltipModel.setEndTimestamp (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.tooltips.rest_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)