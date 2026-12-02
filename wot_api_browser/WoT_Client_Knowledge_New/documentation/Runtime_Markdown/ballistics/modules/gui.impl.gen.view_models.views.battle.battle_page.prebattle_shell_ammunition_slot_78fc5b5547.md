# gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Ballistics and Shells
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot
- **Objects:** 18
- **Updated:** 2026-12-02 11:06:31

## Objects

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/battle/battle_page/prebattle_shell_ammunition_slot.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "IntEnum", 
    "PrebattleShellAmmunitionSlot", 
    "ShellAmmunitionSlot", 
    "ShellBattleState"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.IntEnum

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

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.IntEnum._member_type_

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
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.IntEnum"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getShellState", 
    "setShellState"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.shell_ammunition_slot.ShellAmmunitionSlot"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot.getShellState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot.setShellState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getCount", 
    "getIsInfinity", 
    "getMechanics", 
    "getMechanicsType", 
    "setCount", 
    "setIsInfinity", 
    "setMechanics"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getIsInfinity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getMechanicsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.setCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.setIsInfinity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.setMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellBattleState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "CURRENT", 
    "NEXT", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellBattleState._member_type_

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
  "owner_class": "gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellBattleState"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

## Relationships

- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.common.shell_ammunition_slot.ShellAmmunitionSlot (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot.setShellState (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.PrebattleShellAmmunitionSlot.getShellState (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.IntEnum - **INHERITS** -> __builtin__.int (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.IntEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.IntEnum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.IntEnum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellBattleState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellBattleState - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellBattleState._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot - **INHERITS** -> gui.impl.gen.view_models.views.lobby.tank_setup.common.base_ammunition_slot.BaseAmmunitionSlot (Runtime class __bases__)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getIsInfinity (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.setCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getMechanics (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getMechanicsType (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.setIsInfinity (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.getCount (Runtime class dictionary)
- gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.battle.battle_page.prebattle_shell_ammunition_slot.ShellAmmunitionSlot.setMechanics (Runtime class dictionary)