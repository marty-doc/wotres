# gui.impl.gen.view_models.views.lobby.awards.reward_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.awards.reward_model
- **Objects:** 37
- **Updated:** 2026-12-02 11:06:55

## Objects

### gui.impl.gen.view_models.views.lobby.awards.reward_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/awards/reward_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IntEnum", 
    "ItemBonusModel", 
    "RentTypeEnum", 
    "RewardModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.IntEnum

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

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.IntEnum._member_type_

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
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.IntEnum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getItem", 
    "getOverlayType", 
    "setItem", 
    "setOverlayType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RentTypeEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BATTLES", 
    "DAYS", 
    "NONE", 
    "WINS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RentTypeEnum._member_type_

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
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RentTypeEnum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "_initialize", 
    "getIcon", 
    "getIconBig", 
    "getIconSmall", 
    "getIsFromStorage", 
    "getIsVehicleOnChoice", 
    "getItem", 
    "getItemID", 
    "getUserName", 
    "getVehicleLevel", 
    "getVehicleRentType", 
    "getVehicleRentValue", 
    "getVehicleType", 
    "setIcon", 
    "setIconBig", 
    "setIconSmall", 
    "setIsFromStorage", 
    "setIsVehicleOnChoice", 
    "setItem", 
    "setItemID", 
    "setUserName", 
    "setVehicleLevel", 
    "setVehicleRentType", 
    "setVehicleRentValue", 
    "setVehicleType"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIsFromStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIsVehicleOnChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleRentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleRentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIconBig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIconSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIsFromStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIsVehicleOnChoice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setItemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleRentType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleRentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy, Vehicles

## Relationships

- gui.impl.gen.view_models.views.lobby.awards.reward_model.RentTypeEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RentTypeEnum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RentTypeEnum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.IntEnum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.IntEnum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.item_bonus_model.ItemBonusModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIconSmall (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIsFromStorage (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleRentValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIsVehicleOnChoice (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIsFromStorage (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getItem (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getUserName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIconBig (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getItemID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIconSmall (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIsVehicleOnChoice (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setItem (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setItemID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleRentValue (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setVehicleRentType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIcon (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.setIconBig (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.RewardModel.getVehicleRentType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.getItem (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.getOverlayType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.setItem (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel.setOverlayType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.awards.reward_model.ItemBonusModel._initialize (Runtime class dictionary)