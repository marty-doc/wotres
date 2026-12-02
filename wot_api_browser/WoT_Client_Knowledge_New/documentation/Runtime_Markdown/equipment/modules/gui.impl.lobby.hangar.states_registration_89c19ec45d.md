# gui.impl.lobby.hangar.states_registration

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.hangar.states_registration
- **Objects:** 3
- **Updated:** 2026-12-02 11:12:23

## Objects

### gui.impl.lobby.hangar.states_registration

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/states_registration.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "absolute_import", 
    "hangar", 
    "playlists", 
    "registerStates", 
    "registerTransitions"
  ]
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.states_registration.registerStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

### gui.impl.lobby.hangar.states_registration.registerTransitions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (machine)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Hangar and Garage

## Relationships

- gui.impl.lobby.hangar.states_registration - **IMPORTS** -> gui.impl.lobby.hangar.playlists_states (Runtime module namespace reference)
- gui.impl.lobby.hangar.states_registration - **IMPORTS** -> gui.impl.lobby.hangar.states (Runtime module namespace reference)