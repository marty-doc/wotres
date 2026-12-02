# gui.mods.mod_m_team_sphere_with_marker

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.mods.mod_m_team_sphere_with_marker
- **Objects:** 31
- **Updated:** 2026-12-02 11:14:42

## Objects

### gui.mods.mod_m_team_sphere_with_marker

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mods/mod_m_team_sphere_with_marker.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BigWorld", 
    "LOG_ERRORS", 
    "MARKER_BIT_MASK", 
    "MARKER_STYLE", 
    "Math", 
    "POLL_INTERVAL", 
    "SHARED_DIR", 
    "SPHERE_HEIGHT_OFFSET", 
    "SPHERE_MODEL", 
    "TEAM_FILES", 
    "_BASE_DIR", 
    "_BATTLE_TOKEN", 
    "_ENEMY_IDS", 
    "_GENERATION", 
    "_MARKERS", 
    "_MARKER_CONTROLLER", 
    "_PLAYER_TEAM", 
    "_RUNNING", 
    "_SPHERES", 
    "_clear_spheres", 
    "_create_marker", 
    "_create_sphere", 
    "_ensure_shared_dir", 
    "_get_enemy_ids", 
    "_is_battle_active", 
    "_log_error", 
    "_player", 
    "_player_alive", 
    "_poll", 
    "_read_positions", 
    "_remove_marker", 
    "_remove_sphere", 
    "_start", 
    "_stop", 
    "_update_marker", 
    "_wait_for_battle", 
    "os", 
    "traceback"
  ]
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker.LOG_ERRORS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker.MARKER_BIT_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker.MARKER_STYLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

PVE_GROUND_FLAG

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker.POLL_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker.SHARED_DIR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

D:\WOTTEAM

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker.SPHERE_HEIGHT_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker.SPHERE_MODEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

objects/whiteBall.model

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._BASE_DIR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

D:\Denis\World_of_Tanks_EU\scripts\client\gui\mods

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._BATTLE_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Battle Logic, User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._GENERATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._MARKER_CONTROLLER

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Entities and Components, User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._PLAYER_TEAM

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._RUNNING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._clear_spheres

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._create_marker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle_id, position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._create_sphere

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle_id, position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._ensure_shared_dir

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._get_enemy_ids

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player, own_team)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._is_battle_active

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._log_error

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._player

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._player_alive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._poll

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (generation)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._read_positions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (team)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._remove_marker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle_id)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._remove_sphere

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle_id)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._stop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._update_marker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle_id, position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Interface and HUD

### gui.mods.mod_m_team_sphere_with_marker._wait_for_battle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Battle Interface and HUD

## Relationships

- gui.mods.mod_m_team_sphere_with_marker - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.mods.mod_m_team_sphere_with_marker - **IMPORTS** -> traceback (Runtime module namespace reference)
- gui.mods.mod_m_team_sphere_with_marker - **IMPORTS** -> os (Runtime module namespace reference)
- gui.mods.mod_m_team_sphere_with_marker - **IMPORTS** -> BigWorld (Runtime module namespace reference)