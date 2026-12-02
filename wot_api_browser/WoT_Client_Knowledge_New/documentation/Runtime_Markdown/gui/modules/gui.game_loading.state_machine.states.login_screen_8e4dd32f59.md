# gui.game_loading.state_machine.states.login_screen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.game_loading.state_machine.states.login_screen
- **Objects:** 14
- **Updated:** 2026-12-02 11:05:46

## Objects

### gui.game_loading.state_machine.states.login_screen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/states/login_screen.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "GameLoadingStates", 
    "ImageViewSettingsModel", 
    "LoginScreenState", 
    "StateFlags", 
    "StaticSlideState", 
    "game_loading_bindings", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.game_loading.state_machine.states.login_screen.GameLoadingStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "CLIENT_INIT", 
    "CLIENT_INIT_LOADING", 
    "CLIENT_INIT_LOADING_PROGRESS", 
    "CLIENT_INIT_LOADING_SLIDE", 
    "CLIENT_INIT_LOADING_STATUS", 
    "CLIENT_INIT_LOADING_STUB", 
    "CLIENT_INIT_LOGOS", 
    "IDLE", 
    "LOGIN_SCREEN", 
    "PLAYER_LOADING", 
    "PLAYER_LOADING_PROGRESS", 
    "PLAYER_LOADING_SLIDE", 
    "PLAYER_LOADING_STATUS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.game_loading.state_machine.states.login_screen.GameLoadingStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.login_screen.GameLoadingStates"
}

**Additional Topics:** Equipment and Consumables

### gui.game_loading.state_machine.states.login_screen.ImageViewSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ageRatingPath", 
    "contentState", 
    "info", 
    "minimalDuration", 
    "showSmallLogo", 
    "showVfx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_loading.state_machine.states.login_screen.LoginScreenState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_Node__counter", 
    "_nextSlideDuration", 
    "_onEntered", 
    "nextSlideDuration"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.slide.StaticSlideState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.game_loading.state_machine.states.login_screen.LoginScreenState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.login_screen.LoginScreenState"
}

**Additional Topics:** Equipment and Consumables

### gui.game_loading.state_machine.states.login_screen.LoginScreenState.nextSlideDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.login_screen.LoginScreenState"
}

**Additional Topics:** Equipment and Consumables

### gui.game_loading.state_machine.states.login_screen.StateFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "DEEP_HISTORY", 
    "FINAL", 
    "HISTORY", 
    "HISTORY_TYPE_MASK", 
    "INITIAL", 
    "MAX", 
    "PARALLEL", 
    "SHALLOW_HISTORY", 
    "SINGULAR", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.game_loading.state_machine.states.login_screen.StaticSlideState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_image", 
    "_imageViewSettings", 
    "_images", 
    "_onEntered", 
    "_onExited", 
    "lastShownImage", 
    "setImage", 
    "timeLeft"
  ], 
  "bases": [
    "gui.game_loading.state_machine.states.base.BaseState"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.game_loading.state_machine.states.login_screen.StaticSlideState._onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.login_screen.StaticSlideState"
}

**Additional Topics:** Equipment and Consumables

### gui.game_loading.state_machine.states.login_screen.StaticSlideState._onExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.login_screen.StaticSlideState"
}

**Additional Topics:** Equipment and Consumables

### gui.game_loading.state_machine.states.login_screen.StaticSlideState.lastShownImage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.login_screen.StaticSlideState"
}

**Additional Topics:** Equipment and Consumables

### gui.game_loading.state_machine.states.login_screen.StaticSlideState.setImage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.states.login_screen.StaticSlideState"
}

**Additional Topics:** Equipment and Consumables

### gui.game_loading.state_machine.states.login_screen.StaticSlideState.timeLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_loading.state_machine.states.login_screen.StaticSlideState"
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.game_loading.state_machine.states.login_screen.StaticSlideState - **INHERITS** -> gui.game_loading.state_machine.states.base.BaseState (Runtime class __bases__)
- gui.game_loading.state_machine.states.login_screen.StaticSlideState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.login_screen.StaticSlideState.lastShownImage (Runtime property descriptor)
- gui.game_loading.state_machine.states.login_screen.StaticSlideState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.login_screen.StaticSlideState.timeLeft (Runtime property descriptor)
- gui.game_loading.state_machine.states.login_screen.StaticSlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.login_screen.StaticSlideState.setImage (Runtime class dictionary)
- gui.game_loading.state_machine.states.login_screen.StaticSlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.login_screen.StaticSlideState._onExited (Runtime class dictionary)
- gui.game_loading.state_machine.states.login_screen.StaticSlideState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.login_screen.StaticSlideState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.login_screen - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_loading.state_machine.states.login_screen.LoginScreenState - **INHERITS** -> gui.game_loading.state_machine.states.slide.StaticSlideState (Runtime class __bases__)
- gui.game_loading.state_machine.states.login_screen.LoginScreenState - **DECLARES_PROPERTY** -> gui.game_loading.state_machine.states.login_screen.LoginScreenState.nextSlideDuration (Runtime property descriptor)
- gui.game_loading.state_machine.states.login_screen.LoginScreenState - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.login_screen.LoginScreenState._onEntered (Runtime class dictionary)
- gui.game_loading.state_machine.states.login_screen.ImageViewSettingsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.states.login_screen - **IMPORTS** -> game_loading_bindings (Runtime module namespace reference)
- gui.game_loading.state_machine.states.login_screen.GameLoadingStates - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.states.login_screen.GameLoadingStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_loading.state_machine.states.login_screen.GameLoadingStates - **DECLARES_METHOD** -> gui.game_loading.state_machine.states.login_screen.GameLoadingStates._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.states.login_screen.StateFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)