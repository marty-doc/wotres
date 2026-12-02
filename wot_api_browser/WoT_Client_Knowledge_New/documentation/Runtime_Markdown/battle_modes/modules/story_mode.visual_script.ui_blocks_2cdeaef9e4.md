# story_mode.visual_script.ui_blocks

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/story_mode.visual_script.ui_blocks
- **Objects:** 30
- **Updated:** 2026-12-02 11:23:03

## Objects

### story_mode.visual_script.ui_blocks

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

story_mode/scripts/client/story_mode/visual_script/ui_blocks.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLE_VIEW_ALIASES", 
    "BattleHUDEventMeta", 
    "Block", 
    "IS_EDITOR", 
    "SLOT_TYPE", 
    "SetAnimatedHintPenetrationMessage", 
    "ShowWinMessage", 
    "absolute_import", 
    "aih_constants", 
    "dependencyImporter", 
    "errorVScript", 
    "observers"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.BATTLE_VIEW_ALIASES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 133, 
  "attribute_names": [
    "ACCURACY_DECORATIVE_CROSSHAIR", 
    "AUTORELOADER_SURGE_WIDGET", 
    "AUXILIARY_ROCKET_LAUNCHER_WIDGET", 
    "BATTLE_DAMAGE_LOG_PANEL", 
    "BATTLE_END_WARNING_PANEL", 
    "BATTLE_HINT", 
    "BATTLE_LEVEL_PANEL", 
    "BATTLE_LOADING", 
    "BATTLE_MESSENGER", 
    "BATTLE_NOTIFIER", 
    "BATTLE_ROYALE_WINNER_CONGRATS", 
    "BATTLE_STATISTIC_DATA_CONTROLLER", 
    "BATTLE_TEAM_PANEL", 
    "BATTLE_TIMER", 
    "BATTLE_VEHICLE_CONFIGURATOR", 
    "BATTLE_VEH_MODULES_CONFIGURATOR_CMP", 
    "BR_PLAYER_STATS_IN_BATTLE", 
    "BR_RESPAWN_MESSAGE_PANEL", 
    "BR_SELECT_RESPAWN", 
    "BR_SHAMROCK_COLLECT", 
    "BR_SHAMROCK_CONTROLLER", 
    "BR_SHAMROCK_SIDEBAR", 
    "BR_TIMERS_PANEL", 
    "BUSTLE_FEED_WIDGET", 
    "CALLOUT_PANEL", 
    "CHARGEABLE_BURST_WIDGET", 
    "CHARGE_SHOT_WIDGET", 
    "COMP7_BANS_PROGRESS_WIDGET", 
    "COMP7_BANS_WIDGET", 
    "COMP7_SIXTH_SENSE_INDICATOR", 
    "COMP7_TANK_CAROUSEL", 
    "COMP7_TANK_CAROUSEL_FILTER_POPOVER", 
    "CONCENTRATION_DECORATIVE_CROSSHAIR", 
    "CONCENTRATION_WIDGET", 
    "CONSUMABLES_PANEL", 
    "CORRODING_SHOT_INDICATOR", 
    "CROSSHAIR_PANEL", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_INFO_PANEL", 
    "DAMAGE_PANEL", 
    "DEATH_CAM_HUD", 
    "DEBUG_PANEL", 
    "DECORATIVE_CROSSHAIR_PANEL", 
    "DUAL_GUN_PANEL", 
    "EVENT_BUFFS_PANEL", 
    "EVENT_DESTROY_TIMERS_PANEL", 
    "EVENT_OBJECTIVES", 
    "EVENT_POINT_COUNTER", 
    "EVENT_POSTMORTEM_PANEL", 
    "EVENT_STATS", 
    "EVENT_TIMER", 
    "FLAG_NOTIFICATION", 
    "FRAG_CORRELATION_BAR", 
    "FRAG_PANEL", 
    "FULLSCREEN_MAP", 
    "FULL_STATS", 
    "FURY_DECORATIVE_CROSSHAIR", 
    "GAME_MESSAGES_PANEL", 
    "GRINCH_HUD", 
    "HELP_DETAILED", 
    "HINT_PANEL", 
    "HIT_DIRECTION", 
    "KILL_CAM_SOUND_PLAYER", 
    "LOW_CHARGE_SHOT_WIDGET", 
    "MAPS_TRAINING_GOALS", 
    "MAP_INFO_TIP", 
    "MARKERS_2D", 
    "MINIMAP", 
    "NEWBIE_HINT", 
    "OVERHEAT_DECORATIVE_CROSSHAIR", 
    "PENETRATION_PANEL", 
    "PERSONAL_RESERVES_TAB", 
    "PIERCING_DEBUG_PANEL", 
    "PILLBOX_SIEGE_DECORATIVE_CROSSHAIR", 
    "PILLBOX_SIEGE_WIDGET", 
    "PLAYERS_PANEL", 
    "PLAYERS_PANEL_EVENT", 
    "PLAYER_MESSAGES", 
    "POINT_OF_INTEREST_NOTIFICATIONS_PANEL", 
    "POSTMORTEM_INFO_PAGE", 
    "POSTMORTEM_PANEL", 
    "POWER_WIDGET", 
    "PREBATTLE_AMMUNITION_PANEL", 
    "PREBATTLE_TIMER", 
    "PREDICTION_INDICATOR", 
    "PROPELLANT_GUN_WIDGET", 
    "PVE_PLAYER_LIVES", 
    "PVE_PRIMARY_OBJECTIVE", 
    "PVE_PROGRESS_COUNTER", 
    "PVE_SECONDARY_OBJECTIVES", 
    "QUEST_PROGRESS_TOP_VIEW", 
    "RADAR_BUTTON", 
    "RADIAL_MENU", 
    "RECHARGEABLE_NITRO_WIDGET", 
    "REPAIR_POINT_TIMER", 
    "REPORT_BUG", 
    "RIBBONS_PANEL", 
    "ROCKET_ACCELERATOR_INDICATOR", 
    "ROLE_DESCRIPTION", 
    "SHELL_CALIBRATION_WIDGET", 
    "SHELL_PARAMS_SWITCHER_WIDGET", 
    "SIEGE_MODE_INDICATOR", 
    "SIGHT_POINTER_SPOTTED_INDICATOR", 
    "SIGHT_POINTER_UNDER_SCANNING_INDICATOR", 
    "SIGHT_POINTER_WIDGET", 
    "SITUATION_INDICATORS", 
    "SIXTH_SENSE", 
    "SPECTATOR_VIEW", 
    "SPEC_BOOST_MODE_WIDGET", 
    "STAGED_JET_BOOSTERS_WIDGET", 
    "STANCE_DANCE_WIDGET_FIGHT", 
    "STANCE_DANCE_WIDGET_TURBO", 
    "STATIONARY_RELOAD_WIDGET", 
    "STATUS_NOTIFICATIONS_PANEL", 
    "SUPPORT_WEAPON", 
    "TAB_CONTENT", 
    "TARGET_DESIGNATOR_UNSPOTTED_MARKER", 
    "TARGET_DESIGNATOR_WIDGET", 
    "TEAM_BASES_PANEL", 
    "TEMPERATURE_GUN_HEAT_ZONES_WIDGET", 
    "TEMPERATURE_GUN_OVERHEAT_DECORATIVE_CROSSHAIR", 
    "TEMPERATURE_GUN_OVERHEAT_WIDGET", 
    "TIMERS_PANEL", 
    "UPGRADE_PANEL", 
    "VEHICLE_ERROR_MESSAGES", 
    "VEHICLE_MECHANICS_PANELS", 
    "VEHICLE_MESSAGES", 
    "WHEELED_DASH_WIDGET", 
    "WIDGETS_PANEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### story_mode.visual_script.ui_blocks.BattleHUDEventMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "blockIcon"
  ], 
  "bases": [
    "visual_script_client.battle_hud_block.BattleHUDMeta"
  ]
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### story_mode.visual_script.ui_blocks.BattleHUDEventMeta.blockIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.BattleHUDEventMeta"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers

### story_mode.visual_script.ui_blocks.Block

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_getInitParams", 
    "_getSlots", 
    "_makeDataInputSlot", 
    "_makeDataOutputSlot", 
    "_makeEventInputSlot", 
    "_makeEventOutputSlot", 
    "_writeLog", 
    "blockId", 
    "captionText", 
    "isOnFinishScriptCallRequired", 
    "isOnStartScriptCallRequired", 
    "onFinishScript", 
    "onStartScript", 
    "planName", 
    "validate", 
    "validateAllRequired"
  ], 
  "bases": [
    "visual_script.block.Meta"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.Block._getInitParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.Block._getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.Block._makeDataInputSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### story_mode.visual_script.ui_blocks.Block._makeDataOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, slotType, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.Block._makeEventInputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, fun)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Controls and Input

### story_mode.visual_script.ui_blocks.Block._makeEventOutputSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### story_mode.visual_script.ui_blocks.Block._writeLog

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.Block.blockId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.Block.captionText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### story_mode.visual_script.ui_blocks.Block.isOnFinishScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### story_mode.visual_script.ui_blocks.Block.isOnStartScriptCallRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### story_mode.visual_script.ui_blocks.Block.onFinishScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.Block.onStartScript

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.Block.planName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.Block.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### story_mode.visual_script.ui_blocks.Block.validateAllRequired

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.Block"
}

**Additional Topics:** Equipment and Consumables, Security and Validation

### story_mode.visual_script.ui_blocks.IS_EDITOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.SLOT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 42, 
  "attribute_names": [
    "AI_ZONE_CENTER", 
    "ANGLE", 
    "AREA_TRIGGER", 
    "ARENA", 
    "BOOL", 
    "COLOR", 
    "CONTROL_POINT", 
    "DICTIONARY", 
    "ENTITY", 
    "E_ARENA_PERIOD", 
    "E_FINISH_REASON", 
    "E_MODULE_STATE", 
    "E_VEHICLE_DEVICE", 
    "E_VEHICLE_STATUS", 
    "E_VEHICLE_TANKMAN", 
    "FLOAT", 
    "GAME_OBJECT", 
    "ID", 
    "INT", 
    "LOOT_ADVANCED", 
    "LOOT_BASIC", 
    "MARKER_POINT", 
    "MATRIX4", 
    "PATROL_NODE", 
    "PERK", 
    "POINT_OF_INTEREST_UDO", 
    "PVE_SPAWN_POINT", 
    "RESOURCE", 
    "SOUND", 
    "SPAWN_POINT", 
    "STR", 
    "TRIGGER_VEHICLE_AREA", 
    "UDO", 
    "VECTOR2", 
    "VECTOR3", 
    "VECTOR4", 
    "VEHICLE", 
    "VEHICLE_ATTR_FACTOR"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.SetAnimatedHintPenetrationMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_SHOT_RESULT_TO_PIERCING_CHANCE_HINT", 
    "_execute", 
    "validate"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.battle_hud_block.BattleHUDEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables, Penetration and Ricochets

### story_mode.visual_script.ui_blocks.SetAnimatedHintPenetrationMessage._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.SetAnimatedHintPenetrationMessage"
}

**Additional Topics:** Equipment and Consumables, Penetration and Ricochets

### story_mode.visual_script.ui_blocks.SetAnimatedHintPenetrationMessage.validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.SetAnimatedHintPenetrationMessage"
}

**Additional Topics:** Equipment and Consumables, Penetration and Ricochets, Security and Validation

### story_mode.visual_script.ui_blocks.ShowWinMessage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_execute"
  ], 
  "bases": [
    "visual_script.block.Block", 
    "visual_script_client.battle_hud_block.BattleHUDEventMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.ShowWinMessage._execute

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "story_mode.visual_script.ui_blocks.ShowWinMessage"
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.dependencyImporter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*modules)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### story_mode.visual_script.ui_blocks.errorVScript

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (owner, msg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- story_mode.visual_script.ui_blocks.SetAnimatedHintPenetrationMessage - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- story_mode.visual_script.ui_blocks.SetAnimatedHintPenetrationMessage - **INHERITS** -> visual_script_client.battle_hud_block.BattleHUDEventMeta (Runtime class __bases__)
- story_mode.visual_script.ui_blocks.SetAnimatedHintPenetrationMessage - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.SetAnimatedHintPenetrationMessage._execute (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.SetAnimatedHintPenetrationMessage - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.SetAnimatedHintPenetrationMessage.validate (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.BATTLE_VIEW_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.ui_blocks.BattleHUDEventMeta - **INHERITS** -> visual_script_client.battle_hud_block.BattleHUDMeta (Runtime class __bases__)
- story_mode.visual_script.ui_blocks.BattleHUDEventMeta - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.BattleHUDEventMeta.blockIcon (Runtime class dictionary)
- story_mode.visual_script.ui_blocks - **IMPORTS** -> aih_constants (Runtime module namespace reference)
- story_mode.visual_script.ui_blocks - **IMPORTS** -> story_mode.gui.app_loader.observers (Runtime module namespace reference)
- story_mode.visual_script.ui_blocks.SLOT_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- story_mode.visual_script.ui_blocks.ShowWinMessage - **INHERITS** -> visual_script.block.Block (Runtime class __bases__)
- story_mode.visual_script.ui_blocks.ShowWinMessage - **INHERITS** -> visual_script_client.battle_hud_block.BattleHUDEventMeta (Runtime class __bases__)
- story_mode.visual_script.ui_blocks.ShowWinMessage - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.ShowWinMessage._execute (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **INHERITS** -> visual_script.block.Meta (Runtime class __bases__)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block._getInitParams (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block.isOnStartScriptCallRequired (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block.onStartScript (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block.blockId (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block._makeEventInputSlot (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block.validateAllRequired (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block.isOnFinishScriptCallRequired (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block.validate (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block._writeLog (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block._makeEventOutputSlot (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block.planName (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block._makeDataOutputSlot (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block._getSlots (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block._makeDataInputSlot (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block.onFinishScript (Runtime class dictionary)
- story_mode.visual_script.ui_blocks.Block - **DECLARES_METHOD** -> story_mode.visual_script.ui_blocks.Block.captionText (Runtime class dictionary)