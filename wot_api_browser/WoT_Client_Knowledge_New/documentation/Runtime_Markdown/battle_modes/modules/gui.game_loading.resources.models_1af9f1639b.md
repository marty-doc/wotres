# gui.game_loading.resources.models

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.game_loading.resources.models
- **Objects:** 10
- **Updated:** 2026-12-02 11:05:42

## Objects

### gui.game_loading.resources.models

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_loading/resources/models.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseResourceModel", 
    "InfoStyles", 
    "LocalImageModel", 
    "LogoModel", 
    "Optional", 
    "StatusTextModel", 
    "TYPE_CHECKING", 
    "Union"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_loading.resources.models.BaseResourceModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "minShowTimeSec"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_loading.resources.models.InfoStyles

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CHINA", 
    "DEFAULT", 
    "KOREA", 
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

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_loading.resources.models.InfoStyles._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_loading.resources.models.InfoStyles"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, User Interface

### gui.game_loading.resources.models.LocalImageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "descriptionText", 
    "imageAbsolutePath", 
    "imageRelativePath", 
    "localizationText", 
    "transition", 
    "vfx"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_loading.resources.models.LogoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "info", 
    "infoStyle", 
    "showCopyright", 
    "showVersion", 
    "transition", 
    "type"
  ], 
  "bases": [
    "gui.game_loading.resources.models.BaseResourceModel"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_loading.resources.models.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_loading.resources.models.StatusTextModel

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, Localization and Text

### gui.game_loading.resources.models.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.game_loading.resources.models.Union

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

## Relationships

- gui.game_loading.resources.models.LocalImageModel - **INHERITS** -> gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)
- gui.game_loading.resources.models.StatusTextModel - **INHERITS** -> gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)
- gui.game_loading.resources.models.InfoStyles - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.game_loading.resources.models.InfoStyles - **INHERITS** -> gui.game_loading.resources.consts.EnumWithValues (Runtime class __bases__)
- gui.game_loading.resources.models.InfoStyles - **DECLARES_METHOD** -> gui.game_loading.resources.models.InfoStyles._member_type_ (Runtime class dictionary)
- gui.game_loading.resources.models.BaseResourceModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_loading.resources.models.LogoModel - **INHERITS** -> gui.game_loading.resources.models.BaseResourceModel (Runtime class __bases__)