# comp7_core.gui.impl.lobby.role_skill_slot_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_core.gui.impl.lobby.role_skill_slot_presenter
- **Objects:** 49
- **Updated:** 2026-12-02 10:58:34

## Objects

### comp7_core.gui.impl.lobby.role_skill_slot_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/impl/lobby/role_skill_slot_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BackportTooltipWindow", 
    "R", 
    "RoleSkillSlotModel", 
    "RoleSkillSlotPresenter", 
    "ViewComponent", 
    "absolute_import", 
    "createTooltipData", 
    "g_currentVehicle"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.BackportTooltipWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.R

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

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getRoleSkill", 
    "getTooltipBody", 
    "getTooltipHeader", 
    "getTooltipId", 
    "setRoleSkill", 
    "setTooltipBody", 
    "setTooltipHeader", 
    "setTooltipId"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.getRoleSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.getTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.getTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.setRoleSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.setTooltipBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.setTooltipHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_RoleSkillSlotPresenter__getCurrentVehicleRoleEquipmentKey", 
    "_RoleSkillSlotPresenter__getCurrentVehicleRoleSkill", 
    "_RoleSkillSlotPresenter__getCurrentVehicleRoleSkillLevel", 
    "_RoleSkillSlotPresenter__updateRoleSkillSlot", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_getVehicle", 
    "_modeController", 
    "_onLoading", 
    "_roleSkillTooltipId", 
    "createToolTip", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Equipment and Consumables, Crew and Skills, Vehicles

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__updateRoleSkillSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Entities and Components, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._roleSkillTooltipId

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent"
}

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### comp7_core.gui.impl.lobby.role_skill_slot_presenter.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

## Relationships

- comp7_core.gui.impl.lobby.role_skill_slot_presenter.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.setRoleSkill (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel._initialize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.getTooltipId (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.setTooltipBody (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.setTooltipHeader (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.setTooltipId (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.getTooltipHeader (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.getTooltipBody (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotModel.getRoleSkill (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkillLevel (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.createToolTip (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._modeController (Runtime property descriptor)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter.viewModel (Runtime property descriptor)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getVehicle (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleEquipmentKey (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__updateRoleSkillSlot (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._getEvents (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._RoleSkillSlotPresenter__getCurrentVehicleRoleSkill (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.RoleSkillSlotPresenter._roleSkillTooltipId (Runtime property descriptor)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._finalize (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._initChildren (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent.dependencies (Runtime property descriptor)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._setChild (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._registerChild (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._constructChild (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent.prepare (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._onLoading (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._getRoot (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_PROPERTY** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent.dependents (Runtime property descriptor)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._getChild (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent - **DECLARES_METHOD** -> comp7_core.gui.impl.lobby.role_skill_slot_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- comp7_core.gui.impl.lobby.role_skill_slot_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)