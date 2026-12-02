# frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel
- **Objects:** 19
- **Updated:** 2026-12-02 10:59:09

## Objects

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/battle/battle_page/ammunition_panel/ammunition_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BaseAmmunitionPanel", 
    "FLRespawnAmmunitionGroupsController", 
    "FLRespawnAmmunitionPanel", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel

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

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._updateSwitchingProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isInProgress)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.changeSelectedSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selectedSection, selectedSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getGroupIdBySection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getSectionsByGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.isNewSetupLayoutIndexValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hudGroupID, newLayoutIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSectionsWithKeySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Battle Logic, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Vehicles

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel"
}

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionGroupsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_FLRespawnAmmunitionGroupsController__sessionProvider", 
    "_getGroups"
  ], 
  "bases": [
    "gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionGroupsController._getGroups

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionGroupsController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionPanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_createAmmunitionGroupsController"
  ], 
  "bases": [
    "gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables

### frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionPanel._createAmmunitionGroupsController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionPanel"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionPanel - **INHERITS** -> gui.impl.common.ammunition_panel.base.BaseAmmunitionPanel (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **INHERITS** -> gui.impl.common.base_sub_model_view.BaseSubModelView (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getSectionsByGroup (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.getGroupIdBySection (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_PROPERTY** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.viewModel (Runtime property descriptor)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.update (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._createAmmunitionGroupsController (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.onLoading (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSectionsWithKeySettings (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.finalize (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel._updateSwitchingProgress (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateSection (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.isNewSetupLayoutIndexValid (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.changeSelectedSection (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.BaseAmmunitionPanel.updateVehicle (Runtime class dictionary)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionGroupsController - **INHERITS** -> gui.impl.battle.battle_page.ammunition_panel.groups_controller.RespawnAmmunitionGroupsController (Runtime class __bases__)
- frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionGroupsController - **DECLARES_METHOD** -> frontline.gui.impl.battle.battle_page.ammunition_panel.ammunition_panel.FLRespawnAmmunitionGroupsController._getGroups (Runtime class dictionary)