# gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip
- **Objects:** 39
- **Updated:** 2026-12-02 11:11:36

## Objects

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/tooltips/specialization_wot_plus_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IItemsCache", 
    "R", 
    "SpecializationWotPlusTooltip", 
    "SpecializationWotPlusTooltipModel", 
    "ViewImpl", 
    "ViewSettings", 
    "dependency"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading", 
    "vehicleCD", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getVehicleType", 
    "vehicle"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings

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

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel.vehicle (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.SpecializationWotPlusTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.specialization_wot_plus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)