# gui.impl.lobby.crew.personal_case

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.impl.lobby.crew.personal_case
- **Objects:** 4
- **Updated:** 2026-12-02 11:11:30

## Objects

### gui.impl.lobby.crew.personal_case

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/crew/personal_case/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IPersonalTab", 
    "personal_data_view"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.personal_case.IPersonalTab

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "onChangeTankman", 
    "onStopAnimations"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.crew.personal_case.IPersonalTab.onChangeTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.IPersonalTab"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.impl.lobby.crew.personal_case.IPersonalTab.onStopAnimations

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.crew.personal_case.IPersonalTab"
}

**Additional Topics:** Animation, Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.crew.personal_case - **IMPORTS** -> gui.impl.lobby.crew.personal_case.personal_data_view (Runtime module namespace reference)
- gui.impl.lobby.crew.personal_case.IPersonalTab - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.crew.personal_case.IPersonalTab - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.IPersonalTab.onStopAnimations (Runtime class dictionary)
- gui.impl.lobby.crew.personal_case.IPersonalTab - **DECLARES_METHOD** -> gui.impl.lobby.crew.personal_case.IPersonalTab.onChangeTankman (Runtime class dictionary)