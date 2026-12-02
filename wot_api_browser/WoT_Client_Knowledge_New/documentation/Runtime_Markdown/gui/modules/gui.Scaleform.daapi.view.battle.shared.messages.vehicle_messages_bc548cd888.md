# gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages
- **Objects:** 16
- **Updated:** 2026-12-02 11:00:49

## Objects

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/battle/shared/messages/vehicle_messages.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GameEvent", 
    "LOG_DEBUG", 
    "VehicleMessages", 
    "_VEHICLE_STYLE_FORMATTER", 
    "absolute_import", 
    "fading_messages", 
    "g_critMemHandler", 
    "vehicles"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.GameEvent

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

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_VehicleMessages__formatEntity", 
    "_VehicleMessages__handleMemoryCriticalMessage", 
    "_VehicleMessages__handleScreenShotMade", 
    "_VehicleMessages__onShowVehicleMessageByCode", 
    "_VehicleMessages__onShowVehicleMessageByKey", 
    "_addGameListeners", 
    "_dispose", 
    "_getPlayerInfo", 
    "_populate", 
    "_removeGameListeners"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages"
  ]
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__formatEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleMemoryCriticalMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleScreenShotMade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, postfix, entityID, extra, equipmentID, ignoreMessages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByKey

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._addGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entityID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._removeGameListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages._VEHICLE_STYLE_FORMATTER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<font size="%(fontSize)s" face="%(fontFace)s" color="%(fontColor)s">{0}</font>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.g_critMemHandler

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.messages.fading_messages.FadingMessages (Runtime class __bases__)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._getPlayerInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleMemoryCriticalMessage (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByCode (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__formatEntity (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._removeGameListeners (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__handleScreenShotMade (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._VehicleMessages__onShowVehicleMessageByKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.battle.shared.messages.vehicle_messages.VehicleMessages._addGameListeners (Runtime class dictionary)