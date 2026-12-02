# gui.impl.battle.battle_page.ammunition_panel.ammunition_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.battle.battle_page.ammunition_panel.ammunition_panel
- **Objects:** 29
- **Updated:** 2026-12-02 11:06:06

## Objects

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/battle/battle_page/ammunition_panel/ammunition_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "BaseAmmunitionPanel", 
    "PrebattleAmmunitionGroupsController", 
    "PrebattleAmmunitionPanel", 
    "TankSetupConstants", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel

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

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._updateSwitchingProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.changeSelectedSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSection, selectedSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getGroupIdBySection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getSectionsByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.isNewSetupLayoutIndexValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hudGroupID, newLayoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSectionsWithKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_createAmmunitionBlockController", 
    "_createViewModel", 
    "_getGroups", 
    "_isSwitchEnabled", 
    "_setupStates", 
    "onCurrentShellChanged", 
    "onNextShellChanged"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._createAmmunitionBlockController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._createViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._isSwitchEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._setupStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setupSelectorModel, groupSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController.onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController.onNextShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel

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
    "_createAmmunitionGroupsController", 
    "onCurrentShellChanged", 
    "onNextShellChanged"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel.onCurrentShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel.onNextShellChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel"
}

**Additional Topics:** Ballistics and Shells, Battle Logic, Equipment and Consumables

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.TankSetupConstants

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.TankSetupConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.TankSetupConstants"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

## Relationships

- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getSectionsByGroup (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getGroupIdBySection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_PROPERTY** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.viewModel (Runtime property descriptor)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.update (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.onLoading (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSectionsWithKeySettings (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.finalize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._updateSwitchingProgress (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.isNewSetupLayoutIndexValid (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.changeSelectedSection (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateVehicle (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel - **INHERITS** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.TankSetupConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.TankSetupConstants - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.TankSetupConstants._initialize (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController - **INHERITS** -> gui.impl.common.ammunition_panel.ammunition_groups_controller.AmmunitionGroupsController (Runtime class __bases__)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController.onCurrentShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController.onNextShellChanged (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._createAmmunitionBlockController (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._createViewModel (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._setupStates (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._getGroups (Runtime class dictionary)
- gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController - **DECLARES_METHOD** -> gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.PrebattleAmmunitionGroupsController._isSwitchEnabled (Runtime class dictionary)