# holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils
- **Objects:** 25
- **Updated:** 2026-12-02 11:19:17

## Objects

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/gf_notifications/notifications_utils.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "FUNCTIONAL_FLAG", 
    "HangarState", 
    "HolidayOpsState", 
    "absolute_import", 
    "createNavigationAction", 
    "createStylePreviewAction", 
    "getLobbyStateMachine", 
    "getVehicleCDForPreview", 
    "hideVehiclePreview", 
    "isAcceptableState", 
    "showHangar", 
    "showStylePreview", 
    "switchHolidayOpsView"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.FUNCTIONAL_FLAG

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_SESSION", 
    "COMP7", 
    "COMP7_LIGHT", 
    "DEFAULT", 
    "EPIC", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXIT", 
    "E_SPORT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "LAST_STAND", 
    "LEGACY", 
    "LEGACY_BITMASK", 
    "LEGACY_INIT", 
    "LEGACY_INTRO", 
    "LOAD_PAGE", 
    "LOAD_WINDOW", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "MODES_BITMASK", 
    "PRE_QUEUE", 
    "PRE_QUEUE_BITMASK", 
    "PRE_QUEUE_INTRO", 
    "RANDOM", 
    "RANGE", 
    "RANKED", 
    "SET_GLOBAL_LISTENERS", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "SWITCH", 
    "TOURNAMENT", 
    "TRAINING", 
    "UNDEFINED", 
    "UNIT", 
    "UNIT_BITMASK", 
    "UNIT_BROWSER", 
    "UNIT_INTRO"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "STATE_ID", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState"
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "STATE_ID", 
    "VIEW_KEY", 
    "_HolidayOpsState__DEFAULT_CAMERAS", 
    "_HolidayOpsState__friendsService", 
    "_HolidayOpsState__handleSelectedEntityUpdated", 
    "_HolidayOpsState__hangarSpace", 
    "_HolidayOpsState__hoController", 
    "_HolidayOpsState__restoreObjectCamera", 
    "_Node__counter", 
    "_PARENT_CLS", 
    "_getView", 
    "_onEntered", 
    "_onExited", 
    "_switchCameraToTank", 
    "registerStates", 
    "registerTransitions"
  ], 
  "bases": [
    "holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin", 
    "gui.lobby_state_machine.states.ViewLobbyState"
  ]
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState"
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._HolidayOpsState__restoreObjectCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState"
}

**Additional Topics:** Camera and View, User Interface, Social Features and Communication, Store and Purchases

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._PARENT_CLS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._switchCameraToTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState"
}

**Additional Topics:** Camera and View, User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState.registerStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState.registerTransitions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState"
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.createNavigationAction

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.createStylePreviewAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (style)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.getLobbyStateMachine

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.getVehicleCDForPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (style)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.hideVehiclePreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (back=True, close=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication, Vehicles

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.isAcceptableState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (prbEntity)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.showStylePreview

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Customization, Social Features and Communication

### holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.switchHolidayOpsView

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Social Features and Communication

## Relationships

- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState - **INHERITS** -> holiday_ops.gui.impl.lobby.states.HolidayOpsNavigationMixin (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState - **INHERITS** -> gui.lobby_state_machine.states.ViewLobbyState (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._HolidayOpsState__handleSelectedEntityUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._getView (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._HolidayOpsState__restoreObjectCamera (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._PARENT_CLS (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._onExited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._switchCameraToTank (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HolidayOpsState._onEntered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.FUNCTIONAL_FLAG - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState - **INHERITS** -> gui.impl.lobby.hangar.base.proto_states._HangarStatePrototype (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState.registerStates (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState.registerTransitions (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.gf_notifications.notifications_utils.HangarState._PARENT_CLS (Runtime class dictionary)