# gui.impl.lobby.veh_post_progression.post_progression_intro

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.veh_post_progression.post_progression_intro
- **Objects:** 6
- **Updated:** 2026-12-02 11:14:00

## Objects

### gui.impl.lobby.veh_post_progression.post_progression_intro

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/veh_post_progression/post_progression_intro.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "R", 
    "UI_STORAGE_KEYS", 
    "absolute_import", 
    "getInfoWindowProc", 
    "getPostProgressionInfoWindowProc", 
    "getPostProgressionIntroWindowProc", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_intro.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### gui.impl.lobby.veh_post_progression.post_progression_intro.UI_STORAGE_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACHIEVEMENT_EDIT_VIEW_VISITED", 
    "AUTO_RELOAD_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOOT_HIGHLIGHTS_COUNTER", 
    "AUTO_SHOT_NPD_SHELLS_MARK_IS_SHOWN", 
    "C11N_VEHICLE_LIST_HINT_ACTION_TAKEN", 
    "DISABLE_ANIMATED_TOOLTIP", 
    "DUAL_ACCURACY_HIGHLIGHTS_COUNTER", 
    "DUAL_GUN_HIGHLIGHTS_COUNTER", 
    "FIELD_POST_HINT_IS_SHOWN", 
    "IS_CONFIRM_EMAIL_OVERLAY_ALLOWED", 
    "LIMITED_UI_ALL_NOVICE_RULES_COMPLETED", 
    "MUTABLE_DAMAGE_SHELL_MARK_IS_SHOWN", 
    "NEW_C11N_SECTION_HINT_ACTION_TAKEN", 
    "ONE_TIME_GIFT_INTRO_SHOWN", 
    "OPTIONAL_DEVICE_SETUP_INTRO_SHOWN", 
    "POST_PROGRESSION_INTRO_SHOWN", 
    "REFERRAL_BUTTON_CIRCLES_SHOWN", 
    "ROCKET_ACCELERATION_HIGHLIGHTS_COUNTER", 
    "STEAM_ADD_EMAIL_OVERLAY_SHOWN", 
    "TURBOSHAFT_HIGHLIGHTS_COUNTER", 
    "TWIN_GUN_HIGHLIGHTS_COUNTER", 
    "VEHICLE_C11N_FILTER_HINT_ACTION_TAKEN", 
    "VEH_PREVIEW_POST_PROGRESSION_BULLET_SHOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_intro.getInfoWindowProc

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_intro.getPostProgressionInfoWindowProc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.veh_post_progression.post_progression_intro.getPostProgressionIntroWindowProc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.impl.lobby.veh_post_progression.post_progression_intro.UI_STORAGE_KEYS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.veh_post_progression.post_progression_intro - **IMPORTS** -> typing (Runtime module namespace reference)