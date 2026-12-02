# gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip
- **Objects:** 40
- **Updated:** 2026-12-02 11:11:37

## Objects

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/tooltips/veh_cmp_skills_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "ALL_SKILLS_BY_ROLE_TYPE", 
    "R", 
    "SkillsByRole", 
    "VehCmpSkillsTooltip", 
    "VehCmpSkillsTooltipModel", 
    "ViewImpl", 
    "ViewSettings"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ALL_SKILLS_BY_ROLE_TYPE

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_initialize", 
    "getRole", 
    "getSkills", 
    "getSkillsType", 
    "setRole", 
    "setSkills"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.getRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.getSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.getSkillsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.setRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.setSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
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

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_initialize", 
    "getSkills", 
    "getSkillsType", 
    "setSkills"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel.getSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel.getSkillsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel.setSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings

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

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings"
}

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

## Relationships

- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.getSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.setSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.getSkillsType (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.setRole (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.SkillsByRole.getRole (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltip.viewModel (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip - **EXPOSES_RUNTIME_INSTANCE** -> BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel.setSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel._initialize (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel.getSkills (Runtime class dictionary)
- gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel - **DECLARES_METHOD** -> gui.impl.lobby.crew.tooltips.veh_cmp_skills_tooltip.VehCmpSkillsTooltipModel.getSkillsType (Runtime class dictionary)