# gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model
- **Objects:** 40
- **Updated:** 2026-12-02 11:09:16

## Objects

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/player_subscriptions/wot_subscription_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "Enum", 
    "IntEnum", 
    "SubscriptionModel", 
    "WotPlusPeriodicityEnum", 
    "WotSubscriptionModel", 
    "WotSubscriptionStateEnum", 
    "WotTierEnum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.Enum"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.IntEnum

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.IntEnum._member_type_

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
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.IntEnum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getId", 
    "getImageUriLarge", 
    "getImageUriMedium", 
    "getImageUriSmall", 
    "getName", 
    "getRefreshTime", 
    "getSubscriptionType", 
    "setDescription", 
    "setId", 
    "setImageUriLarge", 
    "setImageUriMedium", 
    "setImageUriSmall", 
    "setName", 
    "setRefreshTime", 
    "setSubscriptionType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getImageUriLarge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getImageUriMedium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getImageUriSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getRefreshTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getSubscriptionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setImageUriLarge

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setImageUriMedium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setImageUriSmall

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setRefreshTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setSubscriptionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotPlusPeriodicityEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "P12MONTHS", 
    "P6MONTHS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Timers and Scheduling

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotPlusPeriodicityEnum._member_type_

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
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotPlusPeriodicityEnum"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Timers and Scheduling

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getIsButtonHighlighted", 
    "getSubscriptionPeriodicity", 
    "getWotSubscriptionState", 
    "getWotTier", 
    "setIsButtonHighlighted", 
    "setSubscriptionPeriodicity", 
    "setWotSubscriptionState", 
    "setWotTier"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.player_subscriptions.subscription_model.SubscriptionModel"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.getIsButtonHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.getSubscriptionPeriodicity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Timers and Scheduling

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.getWotSubscriptionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.getWotTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.setIsButtonHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.setSubscriptionPeriodicity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables, Timers and Scheduling

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.setWotSubscriptionState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.setWotTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionStateEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "CANCELLED", 
    "INACTIVE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionStateEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionStateEnum"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotTierEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "CORE", 
    "NONE", 
    "PRO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotTierEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotTierEnum"
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.Enum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getImageUriLarge (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getImageUriSmall (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getDescription (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setImageUriSmall (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getSubscriptionType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getImageUriMedium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setDescription (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setSubscriptionType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setImageUriMedium (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setImageUriLarge (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getName (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setRefreshTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.setId (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel.getRefreshTime (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.SubscriptionModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.IntEnum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.IntEnum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.subscription_model.SubscriptionModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.setWotSubscriptionState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.getWotTier (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.getSubscriptionPeriodicity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.getIsButtonHighlighted (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.setIsButtonHighlighted (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.setSubscriptionPeriodicity (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.getWotSubscriptionState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionModel.setWotTier (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotTierEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotTierEnum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotTierEnum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotPlusPeriodicityEnum - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotPlusPeriodicityEnum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotPlusPeriodicityEnum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionStateEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionStateEnum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.player_subscriptions.wot_subscription_model.WotSubscriptionStateEnum._member_type_ (Runtime class dictionary)