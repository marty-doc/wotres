# gui.server_events.personal_progress

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.server_events.personal_progress
- **Objects:** 2
- **Updated:** 2026-12-02 11:16:19

## Objects

### gui.server_events.personal_progress

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/server_events/personal_progress/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CONDITION_ICON", 
    "ORDERED_ICON_IDS", 
    "builders", 
    "collectors", 
    "formatters", 
    "metrics_wrappers", 
    "progress", 
    "storage", 
    "strategy", 
    "visitors"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.server_events.personal_progress.CONDITION_ICON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "ASSIST", 
    "ASSIST_RADIO", 
    "ASSIST_STUN", 
    "ASSIST_STUN_DURATION", 
    "ASSIST_STUN_MULTY", 
    "ASSIST_TRACK", 
    "AWARD", 
    "BARREL_MARK", 
    "BASE_CAPTURE", 
    "BASE_DEF", 
    "BATTLES", 
    "CREDITS", 
    "DAMAGE", 
    "DAMAGE_BLOCK", 
    "DISCOVER", 
    "EXPERIENCE", 
    "FIRE", 
    "FOLDER", 
    "GET_DAMAGE", 
    "GET_HIT", 
    "HIT", 
    "HURT_1SHOT", 
    "HURT_VEHICLES", 
    "IMPROVE", 
    "KILL_1SHOT", 
    "KILL_VEHICLES", 
    "MAIN_REPEAT", 
    "MASTER", 
    "METERS", 
    "MODULE_CRIT", 
    "PREPARATION", 
    "PRESTIGE_POINTS", 
    "RAM", 
    "RANK_UP", 
    "SAVE_HP", 
    "SEC_ALIVE", 
    "SURVIVE", 
    "TIMES_GET_DAMAGE", 
    "TOP", 
    "WIN"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

## Relationships

- gui.server_events.personal_progress - **IMPORTS** -> gui.server_events.personal_progress.visitors (Runtime module namespace reference)
- gui.server_events.personal_progress - **IMPORTS** -> gui.server_events.personal_progress.collectors (Runtime module namespace reference)
- gui.server_events.personal_progress - **IMPORTS** -> gui.server_events.personal_progress.storage (Runtime module namespace reference)
- gui.server_events.personal_progress - **IMPORTS** -> gui.server_events.personal_progress.strategy (Runtime module namespace reference)
- gui.server_events.personal_progress - **IMPORTS** -> gui.server_events.personal_progress.progress (Runtime module namespace reference)
- gui.server_events.personal_progress - **IMPORTS** -> gui.server_events.personal_progress.metrics_wrappers (Runtime module namespace reference)
- gui.server_events.personal_progress - **IMPORTS** -> gui.server_events.personal_progress.builders (Runtime module namespace reference)
- gui.server_events.personal_progress - **IMPORTS** -> gui.server_events.personal_progress.formatters (Runtime module namespace reference)