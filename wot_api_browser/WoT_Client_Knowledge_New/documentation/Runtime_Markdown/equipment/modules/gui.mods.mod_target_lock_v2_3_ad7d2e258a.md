# gui.mods.mod_target_lock_v2_3

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.mods.mod_target_lock_v2_3
- **Objects:** 102
- **Updated:** 2026-12-02 11:14:44

## Objects

### gui.mods.mod_target_lock_v2_3

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mods/mod_target_lock_v2_3.pyc

**Documentation:**

Target lock mod with armor-point tracking and lifecycle management.

Compatible target runtime: World of Tanks client using Python 2.7.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 115, 
  "attribute_names": [
    "ARMOR_POINT_EPSILON", 
    "AvatarInputHandler", 
    "BigWorld", 
    "Keys", 
    "MIN_INCIDENCE_COS", 
    "Math", 
    "TankPartIndexes", 
    "_PENETRATION_PROFILE_UNSET", 
    "_acquire_target", 
    "_battle_active", 
    "_battle_callback_id", 
    "_battle_tick", 
    "_camera_center_ray", 
    "_candidate_path_visible", 
    "_choose_tracking_point", 
    "_clear_target", 
    "_clear_target_armor_data", 
    "_clear_target_hull_data", 
    "_clear_target_turret_data", 
    "_collision_is_part", 
    "_compute_piercing_at_distance", 
    "_custom_shot_point_source", 
    "_death_latched", 
    "_find_best_armor_point", 
    "_find_target", 
    "_first_visible_penetrable_point", 
    "_get_current_shell_piercing", 
    "_get_current_shell_piercing_profile", 
    "_get_gun_rotator", 
    "_get_muzzle_world_position", 
    "_get_player", 
    "_get_vehicle_descriptor", 
    "_hull_center", 
    "_input_class_hooked", 
    "_install_class_input_hook", 
    "_install_shot_point_source", 
    "_is_on_arena", 
    "_is_own_tank_alive", 
    "_is_target_alive", 
    "_is_vehicle_alive", 
    "_lifecycle_callback_id", 
    "_lifecycle_started", 
    "_lifecycle_tick", 
    "_original_input_handle_key_event", 
    "_original_shot_point_source", 
    "_own_life_check_time", 
    "_part_bbox_and_offset", 
    "_poll_reset_key", 
    "_poll_rmb", 
    "_process_reset_key", 
    "_process_rmb", 
    "_read_flag", 
    "_refresh_target_coordinates", 
    "_refresh_target_hull_coordinates", 
    "_refresh_target_turret_coordinates", 
    "_reset_aiming_point", 
    "_reset_key_event_seen", 
    "_reset_key_was_down", 
    "_restore_class_input_hook", 
    "_restore_shot_point_source", 
    "_rmb_event_seen", 
    "_rmb_reset", 
    "_rmb_was_down", 
    "_rotator", 
    "_schedule_battle_tick", 
    "_schedule_lifecycle_tick", 
    "_search_and_set_armor_point", 
    "_set_target", 
    "_start_battle", 
    "_stop_battle", 
    "_target", 
    "_target_armor_point", 
    "_target_hull_point", 
    "_target_id", 
    "_target_last_armor_search", 
    "_target_last_life_check", 
    "_target_point", 
    "_target_tracking_local_point", 
    "_target_tracking_mode", 
    "_target_tracking_part", 
    "_target_turret_enable", 
    "_target_turret_point", 
    "_turret_center", 
    "_validate_tracked_armor_point", 
    "_vehicle_local_to_world", 
    "_vehicle_position", 
    "_world_to_vehicle_local", 
    "absolute_import", 
    "aiming_point_reset_key", 
    "aiming_point_update", 
    "armor_scanning_grid_size", 
    "checking_target_availability", 
    "game", 
    "getMatinfo", 
    "get_target", 
    "get_target_armor_point", 
    "get_target_hull_point", 
    "get_target_id", 
    "get_target_point", 
    "get_target_turret_point", 
    "has_target", 
    "is_target_turret_available", 
    "math", 
    "maximum_projectile_angle_to_armor", 
    "start", 
    "stop", 
    "target_lock_button", 
    "target_max_distance", 
    "target_search_angle"
  ]
}

**Additional Topics:** Armor and Protection, Client-Server Communication, User Interface, Vehicles

### gui.mods.mod_target_lock_v2_3.ARMOR_POINT_EPSILON

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Armor and Protection, User Interface

### gui.mods.mod_target_lock_v2_3.MIN_INCIDENCE_COS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3.TankPartIndexes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "ALL", 
    "CHASSIS", 
    "GUN", 
    "HULL", 
    "TURRET", 
    "getName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.mods.mod_target_lock_v2_3.TankPartIndexes.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (idx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_target_lock_v2_3.TankPartIndexes"
}

**Additional Topics:** User Interface, Vehicles

### gui.mods.mod_target_lock_v2_3._acquire_target

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._battle_active

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Logic, User Interface

### gui.mods.mod_target_lock_v2_3._battle_callback_id

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Events and Handlers, User Interface

### gui.mods.mod_target_lock_v2_3._battle_tick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Fast loop: RMB acquisition plus continuous tracking of a locked target.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Timers and Scheduling, Vehicle Physics and Movement

### gui.mods.mod_target_lock_v2_3._camera_center_ray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Return normalized camera-center ray and its world origin.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Camera and View, User Interface

### gui.mods.mod_target_lock_v2_3._candidate_path_visible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player, target, start, end)

**Documentation:**

Check static and dynamic obstructions when client APIs are available.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface

### gui.mods.mod_target_lock_v2_3._choose_tracking_point

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player)

**Documentation:**

Run one tracking state machine: armor point first, hull center fallback.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, User Interface, Vehicle Physics and Movement

### gui.mods.mod_target_lock_v2_3._clear_target

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Drop the lock, clear point data, and restore normal aiming.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, User Interface, Store and Purchases

### gui.mods.mod_target_lock_v2_3._clear_target_armor_data

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Clear armor-point world/local coordinates and part metadata.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, User Interface

### gui.mods.mod_target_lock_v2_3._clear_target_hull_data

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Clear the independent hull-center coordinate.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._clear_target_turret_data

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Clear turret coordinates and disable probing for the current target.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.mods.mod_target_lock_v2_3._collision_is_part

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, part_id, part)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._compute_piercing_at_distance

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Penetration and Ricochets

### gui.mods.mod_target_lock_v2_3._custom_shot_point_source

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._death_latched

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._find_best_armor_point

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player, vehicle)

**Documentation:**

Search hull first, then turret using the currently selected shell.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, Ballistics and Shells, User Interface, Turrets and Guns

### gui.mods.mod_target_lock_v2_3._find_target

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

On RMB only: validate arena/own tank/team, then search a live enemy.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Security and Validation, Vehicles

### gui.mods.mod_target_lock_v2_3._first_visible_penetrable_point

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Find the thinnest visible and penetrable point on one vehicle part.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.mods.mod_target_lock_v2_3._get_current_shell_piercing

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Return current-shell penetration at the requested distance.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Penetration and Ricochets, Ballistics and Shells, Client-Server Communication, User Interface

### gui.mods.mod_target_lock_v2_3._get_current_shell_piercing_profile

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player)

**Documentation:**

Read penetration data for the shell selected in the battle ammo UI.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Penetration and Ricochets, Ballistics and Shells, Battle Logic, User Interface

### gui.mods.mod_target_lock_v2_3._get_gun_rotator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._get_muzzle_world_position

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player)

**Documentation:**

Estimate the current gun muzzle in world coordinates.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.mods.mod_target_lock_v2_3._get_player

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._get_vehicle_descriptor

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Python API and Object Model, Vehicles, XML and Game Configuration

### gui.mods.mod_target_lock_v2_3._hull_center

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Documentation:**

Return the geometric center of the hull in world coordinates.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, User Interface

### gui.mods.mod_target_lock_v2_3._input_class_hooked

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Controls and Input

### gui.mods.mod_target_lock_v2_3._install_class_input_hook

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Controls and Input

### gui.mods.mod_target_lock_v2_3._install_shot_point_source

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Keep the selected point hook installed on the active gun rotator.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.mods.mod_target_lock_v2_3._is_on_arena

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.mods.mod_target_lock_v2_3._is_own_tank_alive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player=)

**Documentation:**

Micro-check: is the player's currently controlled tank alive?

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.mods.mod_target_lock_v2_3._is_target_alive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (target=, target_id=)

**Documentation:**

Micro-check target life state using arena status and live entity.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, BigWorld Engine, Entities and Components, User Interface

### gui.mods.mod_target_lock_v2_3._is_vehicle_alive

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Documentation:**

Return whether a vehicle entity exists, started, and is alive.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface, Vehicles

### gui.mods.mod_target_lock_v2_3._lifecycle_started

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._lifecycle_tick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Wait for a new arena session and a living own tank.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Timers and Scheduling, Vehicles

### gui.mods.mod_target_lock_v2_3._original_input_handle_key_event

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Events and Handlers, User Interface, Controls and Input

### gui.mods.mod_target_lock_v2_3._original_shot_point_source

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._own_life_check_time

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-999.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._part_bbox_and_offset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, part)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._poll_reset_key

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._poll_rmb

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._process_reset_key

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (is_down, key, is_repeat)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.mods.mod_target_lock_v2_3._process_rmb

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (is_down, key, is_repeat)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### gui.mods.mod_target_lock_v2_3._read_flag

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._refresh_target_coordinates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Refresh independent hull/turret center coordinates.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.mods.mod_target_lock_v2_3._refresh_target_hull_coordinates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Refresh hull-center coordinates independently; clear on failure.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._refresh_target_turret_coordinates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Refresh turret-center coordinates on every update; clear on failure.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.mods.mod_target_lock_v2_3._reset_aiming_point

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Clear only the selected point; keep the currently locked vehicle.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Aiming and Accuracy, User Interface, Vehicles

### gui.mods.mod_target_lock_v2_3._reset_key_event_seen

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.mods.mod_target_lock_v2_3._reset_key_was_down

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._restore_class_input_hook

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Controls and Input, Store and Purchases

### gui.mods.mod_target_lock_v2_3._restore_shot_point_source

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Store and Purchases

### gui.mods.mod_target_lock_v2_3._rmb_event_seen

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Events and Handlers, User Interface

### gui.mods.mod_target_lock_v2_3._rmb_reset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._rmb_was_down

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._rotator

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._schedule_battle_tick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delay)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, Battle Logic, User Interface

### gui.mods.mod_target_lock_v2_3._schedule_lifecycle_tick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (delay)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Timers and Scheduling, User Interface

### gui.mods.mod_target_lock_v2_3._search_and_set_armor_point

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player)

**Documentation:**

Run a full hull-then-turret search and store the selected point.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, User Interface, Store and Purchases, Turrets and Guns

### gui.mods.mod_target_lock_v2_3._set_target

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, vehicle_id)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._start_battle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Start input handling and target tracking for a living arena player.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Controls and Input, Vehicle Physics and Movement

### gui.mods.mod_target_lock_v2_3._stop_battle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Stop battle work and release every hook and target-related value.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### gui.mods.mod_target_lock_v2_3._target

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._target_armor_point

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Armor and Protection, User Interface

### gui.mods.mod_target_lock_v2_3._target_hull_point

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._target_id

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._target_last_armor_search

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-999.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Armor and Protection, User Interface

### gui.mods.mod_target_lock_v2_3._target_last_life_check

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-999.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._target_point

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3._target_tracking_local_point

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.mods.mod_target_lock_v2_3._target_tracking_mode

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicle Physics and Movement

### gui.mods.mod_target_lock_v2_3._target_tracking_part

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.mods.mod_target_lock_v2_3._target_turret_enable

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.mods.mod_target_lock_v2_3._target_turret_point

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.mods.mod_target_lock_v2_3._turret_center

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Documentation:**

Return the turret bounding-box center, or None when unavailable.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.mods.mod_target_lock_v2_3._validate_tracked_armor_point

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (player)

**Documentation:**

Validate the one stored armor point and refresh its world position.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, User Interface, Security and Validation, Store and Purchases

### gui.mods.mod_target_lock_v2_3._vehicle_local_to_world

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, local_point)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.mods.mod_target_lock_v2_3._vehicle_position

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.mods.mod_target_lock_v2_3._world_to_vehicle_local

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, world_point)

**Documentation:**

Convert a world point to vehicle-local coordinates when supported.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### gui.mods.mod_target_lock_v2_3.aiming_point_reset_key

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

18

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.mods.mod_target_lock_v2_3.aiming_point_update

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.025

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Aiming and Accuracy, User Interface

### gui.mods.mod_target_lock_v2_3.armor_scanning_grid_size

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Armor and Protection, User Interface

### gui.mods.mod_target_lock_v2_3.checking_target_availability

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.25

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3.getMatinfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleEntity, partIndex, matKind, isWheeledVehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3.get_target

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3.get_target_armor_point

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Return the independently stored armor-point world coordinate.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Armor and Protection, User Interface, Store and Purchases

### gui.mods.mod_target_lock_v2_3.get_target_hull_point

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3.get_target_id

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3.get_target_point

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Return the current selected world-space tracking point, or None.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicle Physics and Movement

### gui.mods.mod_target_lock_v2_3.get_target_turret_point

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.mods.mod_target_lock_v2_3.has_target

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3.is_target_turret_available

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Turrets and Guns

### gui.mods.mod_target_lock_v2_3.maximum_projectile_angle_to_armor

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

60.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Armor and Protection, Ballistics and Shells, User Interface

### gui.mods.mod_target_lock_v2_3.start

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Initialize once and wait for an arena with a living player vehicle.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface, Vehicles

### gui.mods.mod_target_lock_v2_3.stop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Documentation:**

Fully stop the mod, cancel callbacks, and restore original hooks.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Store and Purchases

### gui.mods.mod_target_lock_v2_3.target_lock_button

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

257

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3.target_max_distance

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1500.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.mods.mod_target_lock_v2_3.target_search_angle

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

7.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

## Relationships

- gui.mods.mod_target_lock_v2_3 - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.mods.mod_target_lock_v2_3 - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.mods.mod_target_lock_v2_3 - **IMPORTS** -> game (Runtime module namespace reference)
- gui.mods.mod_target_lock_v2_3.TankPartIndexes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.mods.mod_target_lock_v2_3.TankPartIndexes - **DECLARES_METHOD** -> gui.mods.mod_target_lock_v2_3.TankPartIndexes.getName (Runtime class dictionary)
- gui.mods.mod_target_lock_v2_3 - **IMPORTS** -> math (Runtime module namespace reference)
- gui.mods.mod_target_lock_v2_3 - **IMPORTS** -> AvatarInputHandler (Runtime module namespace reference)
- gui.mods.mod_target_lock_v2_3 - **IMPORTS** -> Keys (Runtime module namespace reference)