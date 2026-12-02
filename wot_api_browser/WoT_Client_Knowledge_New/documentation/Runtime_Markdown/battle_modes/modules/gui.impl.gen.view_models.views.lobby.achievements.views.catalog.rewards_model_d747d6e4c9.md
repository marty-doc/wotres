# gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model
- **Objects:** 21
- **Updated:** 2026-12-02 11:06:52

## Objects

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/achievements/views/catalog/rewards_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DogTagType", 
    "IconBonusModel", 
    "IntEnum", 
    "RewardsModel"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.DogTagType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BACKGROUND", 
    "ENGRAVING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.DogTagType._member_type_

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
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.DogTagType"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables, Localization and Text

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "setIcon"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IntEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.int", 
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IntEnum._member_type_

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
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IntEnum"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables, Localization and Text

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_initialize", 
    "getBackgroundId", 
    "getDogTagType", 
    "getEngravingId", 
    "getId", 
    "getPurpose", 
    "setBackgroundId", 
    "setDogTagType", 
    "setEngravingId", 
    "setId", 
    "setPurpose"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel"
  ]
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getBackgroundId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getDogTagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getEngravingId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getPurpose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setBackgroundId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setDogTagType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setEngravingId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setPurpose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel"
}

**Additional Topics:** User Interface, Progression and Economy, Equipment and Consumables

## Relationships

- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel.getIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IconBonusModel.setIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IntEnum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.IntEnum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.icon_bonus_model.IconBonusModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getEngravingId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setEngravingId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setDogTagType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getPurpose (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getBackgroundId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setPurpose (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.setBackgroundId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.RewardsModel.getDogTagType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.DogTagType - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.DogTagType - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.achievements.views.catalog.rewards_model.DogTagType._member_type_ (Runtime class dictionary)