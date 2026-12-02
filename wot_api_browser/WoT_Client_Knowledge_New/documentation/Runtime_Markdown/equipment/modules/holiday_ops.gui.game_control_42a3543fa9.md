# holiday_ops.gui.game_control

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.game_control
- **Objects:** 5
- **Updated:** 2026-12-02 11:18:30

## Objects

### holiday_ops.gui.game_control

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/game_control/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "absolute_import", 
    "awards_controller", 
    "celebrity_controller", 
    "celebrity_scene_controller", 
    "friend_service_controller", 
    "gf_notifications_controller", 
    "gift_machine_controller", 
    "ho_controller", 
    "ho_pet_controller", 
    "ho_trigger_hints_controller", 
    "ho_tutorial_controller", 
    "registerHolidayOpsAwardControllers", 
    "registerHolidayOpsControllers", 
    "registerHolidayOpsSMTypes", 
    "registerHolidayOpsTypes", 
    "steam_completion_controller"
  ]
}

**Additional Topics:** User Interface

### holiday_ops.gui.game_control.registerHolidayOpsAwardControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.game_control.registerHolidayOpsControllers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Entities and Components, User Interface

### holiday_ops.gui.game_control.registerHolidayOpsSMTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### holiday_ops.gui.game_control.registerHolidayOpsTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- holiday_ops.gui.game_control - **IMPORTS** -> holiday_ops.gui.game_control.ho_pet_controller (Runtime module namespace reference)
- holiday_ops.gui.game_control - **IMPORTS** -> holiday_ops.gui.game_control.gf_notifications_controller (Runtime module namespace reference)
- holiday_ops.gui.game_control - **IMPORTS** -> holiday_ops.gui.game_control.awards_controller (Runtime module namespace reference)
- holiday_ops.gui.game_control - **IMPORTS** -> holiday_ops.gui.game_control.celebrity_controller (Runtime module namespace reference)
- holiday_ops.gui.game_control - **IMPORTS** -> holiday_ops.gui.game_control.steam_completion_controller (Runtime module namespace reference)
- holiday_ops.gui.game_control - **IMPORTS** -> holiday_ops.gui.game_control.celebrity_scene_controller (Runtime module namespace reference)
- holiday_ops.gui.game_control - **IMPORTS** -> holiday_ops.gui.game_control.ho_controller (Runtime module namespace reference)
- holiday_ops.gui.game_control - **IMPORTS** -> holiday_ops.gui.game_control.ho_tutorial_controller (Runtime module namespace reference)
- holiday_ops.gui.game_control - **IMPORTS** -> holiday_ops.gui.game_control.gift_machine_controller (Runtime module namespace reference)
- holiday_ops.gui.game_control - **IMPORTS** -> holiday_ops.gui.game_control.friend_service_controller (Runtime module namespace reference)
- holiday_ops.gui.game_control - **IMPORTS** -> holiday_ops.gui.game_control.ho_trigger_hints_controller (Runtime module namespace reference)