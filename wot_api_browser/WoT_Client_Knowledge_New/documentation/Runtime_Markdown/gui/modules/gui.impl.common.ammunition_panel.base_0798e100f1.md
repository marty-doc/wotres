# gui.impl.common.ammunition_panel.base

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.common.ammunition_panel.base
- **Objects:** 26
- **Updated:** 2026-12-02 11:06:10

## Objects

### gui.impl.common.ammunition_panel.base

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/common/ammunition_panel/base.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BaseAmmunitionPanel", 
    "BaseSubModelView", 
    "GROUPS_MAP", 
    "TankSetupConstants", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_controller", 
    "_createAmmunitionGroupsController", 
    "_ctx", 
    "_updateSwitchingProgress", 
    "_vehicle", 
    "changeSelectedSection", 
    "finalize", 
    "getGroupIdBySection", 
    "getSectionsByGroup", 
    "isNewSetupLayoutIndexValid", 
    "onLoading", 
    "update", 
    "updateSection", 
    "updateSectionsWithKeySettings", 
    "updateVehicle", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.common.base_sub_model_view.BaseSubModelView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel._updateSwitchingProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.changeSelectedSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSection, selectedSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.getGroupIdBySection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.getSectionsByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.isNewSetupLayoutIndexValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hudGroupID, newLayoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.updateSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.updateSectionsWithKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
}

### gui.impl.common.ammunition_panel.base.BaseSubModelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_isLoaded", 
    "_removeListeners", 
    "_viewModel", 
    "finalize", 
    "initialize", 
    "isLoaded", 
    "onLoading", 
    "update"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic", 
    "__builtin__.object"
  ]
}

### gui.impl.common.ammunition_panel.base.BaseSubModelView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseSubModelView"
}

### gui.impl.common.ammunition_panel.base.BaseSubModelView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseSubModelView"
}

### gui.impl.common.ammunition_panel.base.BaseSubModelView.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseSubModelView"
}

### gui.impl.common.ammunition_panel.base.BaseSubModelView.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseSubModelView"
}

### gui.impl.common.ammunition_panel.base.BaseSubModelView.isLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseSubModelView"
}

### gui.impl.common.ammunition_panel.base.BaseSubModelView.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseSubModelView"
}

### gui.impl.common.ammunition_panel.base.BaseSubModelView.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.BaseSubModelView"
}

### gui.impl.common.ammunition_panel.base.TankSetupConstants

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.base.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.common.ammunition_panel.base.TankSetupConstants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.common.ammunition_panel.base._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- gui.impl.common.ammunition_panel.base - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.common.ammunition_panel.base - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.common.ammunition_panel.base.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.common.ammunition_panel.base.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseSubModelView - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.common.ammunition_panel.base.BaseSubModelView - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.common.ammunition_panel.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseSubModelView.onLoading (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseSubModelView.finalize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseSubModelView._addListeners (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseSubModelView._removeListeners (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseSubModelView.update (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseSubModelView.initialize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseSubModelView - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseSubModelView.isLoaded (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.getSectionsByGroup (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.getGroupIdBySection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_PROPERTY** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.viewModel (Runtime property descriptor)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.update (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.onLoading (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.updateSectionsWithKeySettings (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.finalize (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel._updateSwitchingProgress (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.updateSection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.isNewSetupLayoutIndexValid (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.changeSelectedSection (Runtime class dictionary)
- gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel.updateVehicle (Runtime class dictionary)