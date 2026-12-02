# gui.Scaleform.managers.cursor_mgr

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.Scaleform.managers.cursor_mgr
- **Objects:** 19
- **Updated:** 2026-12-02 11:03:47

## Objects

### gui.Scaleform.managers.cursor_mgr

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/managers/cursor_mgr.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "BigWorld", 
    "CursorManager", 
    "CursorManagerMeta", 
    "EVENT_BUS_SCOPE", 
    "GUI", 
    "GameEvent", 
    "_CTRL_FLAG", 
    "_logger", 
    "absolute_import", 
    "logging"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.cursor_mgr.CursorManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ARROW", 
    "AUTO", 
    "BUTTON", 
    "DRAG_CLOSE", 
    "DRAG_OPEN", 
    "HAND", 
    "IBEAM", 
    "MOVE", 
    "RESIZE", 
    "ROTATE", 
    "_CursorManager__DAAPI_ERROR", 
    "_CursorManager__restoreDeviceMousePosition", 
    "_CursorManager__saveDeviceMousePosition", 
    "_CursorManager__setSFMousePosition", 
    "_populate", 
    "attachCursor", 
    "detachCursor", 
    "hide", 
    "resetMousePosition", 
    "setCursorForced", 
    "show", 
    "syncCursor"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.CursorManagerMeta.CursorManagerMeta"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.cursor_mgr.CursorManager._CursorManager__restoreDeviceMousePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.cursor_mgr.CursorManager"
}

**Additional Topics:** User Interface, Controls and Input, Store and Purchases

### gui.Scaleform.managers.cursor_mgr.CursorManager._CursorManager__saveDeviceMousePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mouseLeft, mouseTop)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.cursor_mgr.CursorManager"
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.cursor_mgr.CursorManager._CursorManager__setSFMousePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.cursor_mgr.CursorManager"
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.cursor_mgr.CursorManager._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.cursor_mgr.CursorManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.cursor_mgr.CursorManager.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.cursor_mgr.CursorManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.cursor_mgr.CursorManager.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.cursor_mgr.CursorManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.cursor_mgr.CursorManager.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.cursor_mgr.CursorManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.cursor_mgr.CursorManager.resetMousePosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.cursor_mgr.CursorManager"
}

**Additional Topics:** User Interface, Controls and Input

### gui.Scaleform.managers.cursor_mgr.CursorManager.setCursorForced

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cursor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.cursor_mgr.CursorManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.cursor_mgr.CursorManager.show

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.cursor_mgr.CursorManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.cursor_mgr.CursorManager.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.cursor_mgr.CursorManager"
}

**Additional Topics:** User Interface, Client-Server Communication

### gui.Scaleform.managers.cursor_mgr.CursorManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "as_setCursorS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.cursor_mgr.CursorManagerMeta.as_setCursorS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cursor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.cursor_mgr.CursorManagerMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.cursor_mgr.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### gui.Scaleform.managers.cursor_mgr.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** User Interface, Events and Handlers

### gui.Scaleform.managers.cursor_mgr._CTRL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "AIMING_ENABLED", 
    "CURSOR_ATTACHED", 
    "CURSOR_DETACHED", 
    "CURSOR_VISIBLE", 
    "GUI_ENABLED", 
    "MOVING_DISABLED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.managers.cursor_mgr._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

## Relationships

- gui.Scaleform.managers.cursor_mgr.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.managers.cursor_mgr - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.managers.cursor_mgr - **IMPORTS** -> GUI (Runtime module namespace reference)
- gui.Scaleform.managers.cursor_mgr.CursorManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.managers.cursor_mgr.CursorManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.cursor_mgr.CursorManagerMeta.as_setCursorS (Runtime class dictionary)
- gui.Scaleform.managers.cursor_mgr.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.cursor_mgr.CursorManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.CursorManagerMeta.CursorManagerMeta (Runtime class __bases__)
- gui.Scaleform.managers.cursor_mgr.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.managers.cursor_mgr.CursorManager._CursorManager__saveDeviceMousePosition (Runtime class dictionary)
- gui.Scaleform.managers.cursor_mgr.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.managers.cursor_mgr.CursorManager.show (Runtime class dictionary)
- gui.Scaleform.managers.cursor_mgr.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.managers.cursor_mgr.CursorManager.attachCursor (Runtime class dictionary)
- gui.Scaleform.managers.cursor_mgr.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.managers.cursor_mgr.CursorManager._populate (Runtime class dictionary)
- gui.Scaleform.managers.cursor_mgr.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.managers.cursor_mgr.CursorManager.detachCursor (Runtime class dictionary)
- gui.Scaleform.managers.cursor_mgr.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.managers.cursor_mgr.CursorManager.resetMousePosition (Runtime class dictionary)
- gui.Scaleform.managers.cursor_mgr.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.managers.cursor_mgr.CursorManager.hide (Runtime class dictionary)
- gui.Scaleform.managers.cursor_mgr.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.managers.cursor_mgr.CursorManager.syncCursor (Runtime class dictionary)
- gui.Scaleform.managers.cursor_mgr.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.managers.cursor_mgr.CursorManager._CursorManager__setSFMousePosition (Runtime class dictionary)
- gui.Scaleform.managers.cursor_mgr.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.managers.cursor_mgr.CursorManager.setCursorForced (Runtime class dictionary)
- gui.Scaleform.managers.cursor_mgr.CursorManager - **DECLARES_METHOD** -> gui.Scaleform.managers.cursor_mgr.CursorManager._CursorManager__restoreDeviceMousePosition (Runtime class dictionary)
- gui.Scaleform.managers.cursor_mgr - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.managers.cursor_mgr._CTRL_FLAG - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.managers.cursor_mgr - **IMPORTS** -> BigWorld (Runtime module namespace reference)