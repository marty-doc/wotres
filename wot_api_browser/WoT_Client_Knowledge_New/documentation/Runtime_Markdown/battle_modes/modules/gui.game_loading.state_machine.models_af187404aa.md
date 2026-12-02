# gui.game_loading.state_machine.models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.game_loading.state_machine.models
- **Objects:** 10
- **Updated:** 2026-12-02 11:05:43

## Objects

### gui.game_loading.state_machine.models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/state_machine/models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "ContentState", 
    "ImageViewSettingsModel", 
    "LoadingMilestoneModel", 
    "Milestones", 
    "ProgressSettingsModel", 
    "StatusTextModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.models.ContentState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "INVISIBLE", 
    "VISIBLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "values"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.models.ContentState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.models.ContentState"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.state_machine.models.ContentState.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.models.ContentState"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.models.ImageViewSettingsModel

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

**Additional Topics:** User Interface, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.game_loading.state_machine.models.LoadingMilestoneModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "forceApply", 
    "name", 
    "percent", 
    "status"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.models.Milestones

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "CLIENT_LOADING", 
    "CONNECTION", 
    "DISCOUNTS", 
    "DOSSIER", 
    "ENTER", 
    "HANGAR_READY", 
    "HANGAR_SPACE", 
    "HANGAR_SPACE_VEHICLE", 
    "HANGAR_UI_READY", 
    "INVENTORY", 
    "LOAD_CONTENT", 
    "ONBOARDING_ENQUEUED", 
    "PLAYER_DATA", 
    "RECYCLE_BIN", 
    "SAVING_PDC", 
    "SHOP", 
    "SYNCHRONIZE", 
    "UPDATE_VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "gui.game_loading.resources.consts.EnumWithValues"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.models.Milestones._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.state_machine.models.Milestones"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.game_loading.state_machine.models.ProgressSettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "limitPercent", 
    "minTickTimeSec", 
    "startPercent", 
    "ticksInProgress"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_loading.state_machine.models.StatusTextModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "text"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

## Relationships

- gui.game_loading.state_machine.models.ImageViewSettingsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.models.Milestones - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.state_machine.models.Milestones - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.state_machine.models.Milestones - **DECLARES_METHOD** -> gui.game_loading.state_machine.models.Milestones._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.models.LoadingMilestoneModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.models.StatusTextModel - **INHERITS** -> gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)
- gui.game_loading.state_machine.models.ProgressSettingsModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.state_machine.models.ContentState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.game_loading.state_machine.models.ContentState - **DECLARES_METHOD** -> gui.game_loading.state_machine.models.ContentState._member_type_ (Runtime class dictionary)
- gui.game_loading.state_machine.models.ContentState - **DECLARES_METHOD** -> gui.game_loading.state_machine.models.ContentState.values (Runtime class dictionary)