# skeletons.gui

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Animation
- **Identifier:** REPL://module/skeletons.gui
- **Objects:** 7
- **Updated:** 2026-12-02 11:22:45

## Objects

### skeletons.gui

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/skeletons/gui/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "INovelty", 
    "app_loader", 
    "battle_hints", 
    "battle_matters", 
    "battle_results", 
    "battle_session", 
    "challenges", 
    "customization", 
    "event_boards_controllers", 
    "game_control", 
    "game_window_controller", 
    "goodies", 
    "hangar_cameras", 
    "impl", 
    "lobby_context", 
    "login_manager", 
    "offers", 
    "pet_system", 
    "platform", 
    "prb_control", 
    "prebattle_hints", 
    "resource_well", 
    "server_events", 
    "shared", 
    "skill", 
    "sounds", 
    "storage_novelty", 
    "system_messages", 
    "techtree_events", 
    "turret_gun_angles", 
    "web"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.INovelty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "fini", 
    "init", 
    "noveltyCount", 
    "onUpdated", 
    "setAsSeen", 
    "showNovelty"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.INovelty.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.INovelty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.INovelty.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.INovelty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.INovelty.noveltyCount

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.INovelty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.INovelty.setAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "skeletons.gui.INovelty"
}

**Additional Topics:** Equipment and Consumables, User Interface

### skeletons.gui.INovelty.showNovelty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "skeletons.gui.INovelty"
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- skeletons.gui - **IMPORTS** -> skeletons.gui.pet_system (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.goodies (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.lobby_context (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.battle_matters (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.prb_control (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.challenges (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.techtree_events (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.turret_gun_angles (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.customization (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.app_loader (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.event_boards_controllers (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.skill (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.system_messages (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.web (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.login_manager (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.game_control (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.hangar_cameras (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.battle_hints (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.sounds (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.battle_results (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.storage_novelty (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.battle_session (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.resource_well (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.platform (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.offers (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.game_window_controller (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.prebattle_hints (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.shared (Runtime module namespace reference)
- skeletons.gui - **IMPORTS** -> skeletons.gui.server_events (Runtime module namespace reference)
- skeletons.gui.INovelty - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- skeletons.gui.INovelty - **DECLARES_METHOD** -> skeletons.gui.INovelty.fini (Runtime class dictionary)
- skeletons.gui.INovelty - **DECLARES_METHOD** -> skeletons.gui.INovelty.setAsSeen (Runtime class dictionary)
- skeletons.gui.INovelty - **DECLARES_PROPERTY** -> skeletons.gui.INovelty.noveltyCount (Runtime property descriptor)
- skeletons.gui.INovelty - **DECLARES_METHOD** -> skeletons.gui.INovelty.init (Runtime class dictionary)
- skeletons.gui.INovelty - **DECLARES_PROPERTY** -> skeletons.gui.INovelty.showNovelty (Runtime property descriptor)
- skeletons.gui - **IMPORTS** -> skeletons.gui.impl (Runtime module namespace reference)