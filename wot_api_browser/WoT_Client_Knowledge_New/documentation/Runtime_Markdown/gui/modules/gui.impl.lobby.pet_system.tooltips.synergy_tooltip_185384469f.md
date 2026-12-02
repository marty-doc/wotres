# gui.impl.lobby.pet_system.tooltips.synergy_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.pet_system.tooltips.synergy_tooltip
- **Objects:** 50
- **Updated:** 2026-12-02 11:13:02

## Objects

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/pet_system/tooltips/synergy_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "PetUISettings", 
    "R", 
    "SynergyItem", 
    "SynergyTooltip", 
    "SynergyTooltipModel", 
    "ViewImpl", 
    "ViewSettings"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_getSetting", 
    "_setSetting", 
    "addSeenPromoPetID", 
    "getLastSeenSynergyLevel", 
    "getSeenInStoragePetIDs", 
    "getSeenPetNameIDs", 
    "getSeenPromoPetIDs", 
    "setLastSeenSynergyLevel", 
    "setSeenInStoragePetIDs", 
    "setSeenPetNameIDs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings._getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settingName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings._setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, settingName, settingValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.addSeenPromoPetID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, seenPetID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getLastSeenSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getSeenInStoragePetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getSeenPetNameIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getSeenPromoPetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.setLastSeenSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, petID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.setSeenInStoragePetIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, seenPetIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.setSeenPetNameIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, seenPetNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.R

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

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "getSynergyLevel", 
    "getSynergyLevels", 
    "getSynergyPoints", 
    "getSynergyProgression", 
    "isFirstClickSynergyAvailable", 
    "isMaxSynergyLevel", 
    "petController"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyPoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.isFirstClickSynergyAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.isMaxSynergyLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getProgress", 
    "setProgress"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel.getProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel.setProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings._setSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getSeenPetNameIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.setSeenInStoragePetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.setSeenPetNameIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings._getSetting (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getLastSeenSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getSeenPromoPetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.getSeenInStoragePetIDs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.setLastSeenSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.PetUISettings.addSeenPromoPetID (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.isFirstClickSynergyAvailable (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyProgression (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyLevels (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.getSynergyPoints (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyItem.isMaxSynergyLevel (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel.getProgress (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel.setProgress (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.tooltips.synergy_tooltip.SynergyTooltip.viewModel (Runtime property descriptor)