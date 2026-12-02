# gui.impl.lobby.tank_setup.frontline.ammunition_panel

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.tank_setup.frontline.ammunition_panel
- **Objects:** 13
- **Updated:** 2026-12-02 11:13:30

## Objects

### gui.impl.lobby.tank_setup.frontline.ammunition_panel

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/tank_setup/frontline/ammunition_panel.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FrontlineAmmunitionPanelView", 
    "HangarAmmunitionPanelView", 
    "R"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.FrontlineAmmunitionPanelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "createToolTipContent"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView"
  ]
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.FrontlineAmmunitionPanelView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.FrontlineAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_HangarAmmunitionPanelView__onEscKeyDown", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addListeners", 
    "_onChangeSetupIndex", 
    "_onPanelSectionSelected", 
    "_removeListeners", 
    "_settingsCore", 
    "_updateView", 
    "_updateViewModel", 
    "update"
  ], 
  "bases": [
    "gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView"
  ]
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._HangarAmmunitionPanelView__onEscKeyDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._onChangeSetupIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._onPanelSectionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._updateView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._updateViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView"
}

### gui.impl.lobby.tank_setup.frontline.ammunition_panel.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

## Relationships

- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView - **INHERITS** -> gui.impl.lobby.tank_setup.ammunition_panel.base_view.BaseAmmunitionPanelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._addListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._updateView (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._HangarAmmunitionPanelView__onEscKeyDown (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._removeListeners (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView.update (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._onChangeSetupIndex (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._updateViewModel (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_panel.HangarAmmunitionPanelView._onPanelSectionSelected (Runtime class dictionary)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.FrontlineAmmunitionPanelView - **INHERITS** -> gui.impl.lobby.tank_setup.ammunition_panel.hangar_view.HangarAmmunitionPanelView (Runtime class __bases__)
- gui.impl.lobby.tank_setup.frontline.ammunition_panel.FrontlineAmmunitionPanelView - **DECLARES_METHOD** -> gui.impl.lobby.tank_setup.frontline.ammunition_panel.FrontlineAmmunitionPanelView.createToolTipContent (Runtime class dictionary)