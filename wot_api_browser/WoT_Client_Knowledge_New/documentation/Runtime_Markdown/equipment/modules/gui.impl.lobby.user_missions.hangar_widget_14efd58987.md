# gui.impl.lobby.user_missions.hangar_widget

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.user_missions.hangar_widget
- **Objects:** 2
- **Updated:** 2026-12-02 11:13:42

## Objects

### gui.impl.lobby.user_missions.hangar_widget

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/user_missions/hangar_widget/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "absolute_import", 
    "event_banners", 
    "getUserMissionsConfig", 
    "overlap_ctrl", 
    "plugins", 
    "presenters", 
    "providers", 
    "services", 
    "tooltip_positioner", 
    "typing", 
    "user_misson_controller", 
    "utils"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives

### gui.impl.lobby.user_missions.hangar_widget.getUserMissionsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (manager)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Missions and Objectives, Resources and Configuration

## Relationships

- gui.impl.lobby.user_missions.hangar_widget - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.providers (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.presenters (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.plugins (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.overlap_ctrl (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.tooltip_positioner (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.user_misson_controller (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.services (Runtime module namespace reference)
- gui.impl.lobby.user_missions.hangar_widget - **IMPORTS** -> gui.impl.lobby.user_missions.hangar_widget.utils (Runtime module namespace reference)