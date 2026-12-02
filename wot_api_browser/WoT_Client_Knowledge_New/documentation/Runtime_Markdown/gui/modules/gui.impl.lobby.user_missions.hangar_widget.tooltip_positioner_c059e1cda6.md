# gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner
- **Objects:** 5
- **Updated:** 2026-12-02 11:13:49

## Objects

### gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/tooltip_positioner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "TooltipPositionerMixin", 
    "VIEW_OVERLAPPED"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_TooltipPositionerMixin__onWindowPositionChanged", 
    "createToolTip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uniqueID, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin"
}

### gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.VIEW_OVERLAPPED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

viewOverlapped

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

## Relationships

- gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin.createToolTip (Runtime class dictionary)
- gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin - **DECLARES_METHOD** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner.TooltipPositionerMixin._TooltipPositionerMixin__onWindowPositionChanged (Runtime class dictionary)