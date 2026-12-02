# comp7_core.gui.Scaleform.daapi.view.battle.page

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7_core.gui.Scaleform.daapi.view.battle.page
- **Objects:** 148
- **Updated:** 2026-12-02 10:58:30

## Objects

### comp7_core.gui.Scaleform.daapi.view.battle.page

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_core/scripts/client/comp7_core/gui/Scaleform/daapi/view/battle/page.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 49, 
  "attribute_names": [
    "ARENA_BONUS_TYPE", 
    "ARENA_PERIOD", 
    "BATTLE_CTRL_ID", 
    "BATTLE_VIEW_ALIASES", 
    "BattleReplay", 
    "BigWorld", 
    "COMMON_CLASSIC_CONFIG", 
    "CONST_CONTAINER", 
    "CTRL_MODE_NAME", 
    "CallbackDelayer", 
    "Comp7BattlePage", 
    "Comp7BattlePageMeta", 
    "Comp7MarkersManager", 
    "Comp7StartTimerSoundPlayer", 
    "ComponentsConfig", 
    "DynamicAliases", 
    "EVENT_BUS_SCOPE", 
    "EXTENDED_CLASSIC_CONFIG", 
    "GameEvent", 
    "IBattleSessionProvider", 
    "KillCamMarkersManager", 
    "LobbyNotifier", 
    "SoundGroups", 
    "VIEW_ALIAS", 
    "_COMMON_CONFIG", 
    "_COMP7_CONFIG", 
    "_COMP7_VIEW_OVERRIDES", 
    "_Comp7Config", 
    "_ComponentsVisibilityManager", 
    "_DynamicAliases", 
    "_EXTENDED_CONFIG", 
    "_EXTERNAL_COMPONENTS", 
    "_FULL_STATS_ALIAS", 
    "_SOUND_NAME", 
    "absolute_import", 
    "avatar_getter", 
    "crosshair", 
    "dependency", 
    "event_dispatcher", 
    "g_eventBus", 
    "getRoleMessage", 
    "int2roman", 
    "viewitems"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.ARENA_BONUS_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "BATTLE_ROYALE_RANGE", 
    "BATTLE_ROYALE_REGULAR_RANGE", 
    "BATTLE_ROYALE_SOLO", 
    "BATTLE_ROYALE_SQUAD", 
    "BATTLE_ROYALE_SQUAD_RANGE", 
    "BATTLE_ROYALE_TRN_SOLO", 
    "BATTLE_ROYALE_TRN_SQUAD", 
    "BOB", 
    "CLAN", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CYBERSPORT", 
    "EPIC_BATTLE", 
    "EPIC_BATTLE_TRAINING", 
    "EPIC_RANDOM", 
    "EPIC_RANDOM_TRAINING", 
    "EVENT_BATTLES", 
    "EVENT_BATTLES_2", 
    "EVENT_RANDOM", 
    "EXTERNAL_RANGE", 
    "FALLOUT_CLASSIC", 
    "FALLOUT_MULTITEAM", 
    "FALLOUT_RANGE", 
    "FORT_BATTLE_2", 
    "FUN_RANDOM", 
    "GLOBAL_MAP", 
    "GRINCH", 
    "LAST_STAND", 
    "LAST_STAND_HARD", 
    "LAST_STAND_MEDIUM", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "RANDOM_NP2", 
    "RANDOM_RANGE", 
    "RANGE", 
    "RANKED", 
    "REGULAR", 
    "RTS", 
    "RTS_1x1", 
    "RTS_BATTLES", 
    "RTS_BOOTCAMP", 
    "RTS_RANGE", 
    "SORTIE_2", 
    "STORY_MODE_ONBOARDING", 
    "STORY_MODE_REGULAR", 
    "TOURNAMENT", 
    "TOURNAMENT_CLAN", 
    "TOURNAMENT_COMP7", 
    "TOURNAMENT_EVENT", 
    "TOURNAMENT_RANGE", 
    "TOURNAMENT_REGULAR", 
    "TRAINING", 
    "TRAINING_COMP7", 
    "UNKNOWN", 
    "WEEKEND_BRAWL", 
    "WINBACK"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### comp7_core.gui.Scaleform.daapi.view.battle.page.ARENA_PERIOD

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AFTERBATTLE", 
    "BATTLE", 
    "IDLE", 
    "PREBATTLE", 
    "WAITING"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic

### comp7_core.gui.Scaleform.daapi.view.battle.page.BATTLE_CTRL_ID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_VEHICLE_BAN_CTRL", 
    "COMP7_VOIP_CTRL", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.battle_control.battle_constants.BATTLE_CTRL_ID", 
    "constants_utils.ConstInjector"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.BATTLE_VIEW_ALIASES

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

### comp7_core.gui.Scaleform.daapi.view.battle.page.COMMON_CLASSIC_CONFIG

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ComponentsConfig__config", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_ComponentsConfig__viewsConfig", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "_CONST_CONTAINER__doInit", 
    "_CONST_CONTAINER__keyByValue", 
    "getIterator", 
    "getKeyByValue", 
    "hasKey", 
    "hasValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.ALL

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER._CONST_CONTAINER__doInit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.getIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.getKeyByValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.hasKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.hasValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CTRL_MODE_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "ARCADE", 
    "ARTY", 
    "DEATH_FREE_CAM", 
    "DEBUG", 
    "DEFAULT", 
    "DUAL_GUN", 
    "KILL_CAM", 
    "KILL_CAM_MODES", 
    "LOOK_AT_KILLER", 
    "MAP_CASE", 
    "MAP_CASE_ARCADE", 
    "MAP_CASE_ARCADE_EPIC_MINEFIELD", 
    "MAP_CASE_EPIC", 
    "POSTMORTEM", 
    "POSTMORTEM_CONTROL_MODES", 
    "PREBATTLE_HIGHLIGHTS", 
    "RESPAWN_DEATH", 
    "SM_ENTITY_VIEW", 
    "SM_STRATEGIC", 
    "SNIPER", 
    "STRATEGIC", 
    "TWIN_GUN", 
    "VEHICLES_SELECTION", 
    "VIDEO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_Comp7BattlePage__CALLBACK_UPDATE_PERIOD", 
    "_Comp7BattlePage__COMP7_LIGHT_ARENA_BONUS_TYPES", 
    "_Comp7BattlePage__COMP7_RANKED_ARENA_BONUS_TYPES", 
    "_Comp7BattlePage__TIME_TILL_CAMERA_RETURN", 
    "_Comp7BattlePage__handleCalloutDisplayEvent", 
    "_Comp7BattlePage__onArenaPeriodChange", 
    "_Comp7BattlePage__onBattleStarted", 
    "_Comp7BattlePage__onPrebattleInputStateLocked", 
    "_Comp7BattlePage__onSelectionConfirmed", 
    "_Comp7BattlePage__onVehicleChange", 
    "_Comp7BattlePage__onVehicleControlling", 
    "_Comp7BattlePage__processCallout", 
    "_Comp7BattlePage__refreshReturnCallback", 
    "_Comp7BattlePage__returnCamera", 
    "_Comp7BattlePage__sessionProvider", 
    "_Comp7BattlePage__setSelectionConfimed", 
    "_Comp7BattlePage__updateComponentsVisibility", 
    "_Comp7BattlePage__updateCurrVehicleInfo", 
    "_dispose", 
    "_onAvatarCtrlModeChanged", 
    "_onBattleLoadingFinish", 
    "_populate", 
    "_startBattleSession", 
    "_stopBattleSession", 
    "_switchToPostmortem", 
    "_toggleFullStats", 
    "moveSpace", 
    "notifyCursorDragging", 
    "notifyCursorOver3dScene", 
    "showHelp"
  ], 
  "bases": [
    "comp7_core.gui.Scaleform.daapi.view.meta.Comp7BattlePageMeta.Comp7BattlePageMeta"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__handleCalloutDisplayEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__onArenaPeriodChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period, *_, **__)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

**Additional Topics:** Battle Logic

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__onBattleStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__onPrebattleInputStateLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__onSelectionConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__onVehicleChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__onVehicleControlling

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__processCallout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, needShow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__refreshReturnCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__returnCamera

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__setSelectionConfimed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__updateComponentsVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__updateCurrVehicleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

**Additional Topics:** Vehicles

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._onAvatarCtrlModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctrlMode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._onBattleLoadingFinish

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._startBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._stopBattleSession

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._toggleFullStats

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage.moveSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage.notifyCursorDragging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDragging)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage.notifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOver3dScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage.showHelp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "as_onBattleStartedS", 
    "as_onPrebattleInputStateLockedS", 
    "as_onVehicleSelectionConfirmedS", 
    "as_updateVehicleStatusS", 
    "moveSpace", 
    "notifyCursorDragging", 
    "notifyCursorOver3dScene", 
    "showHelp"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.page.ClassicPage"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.as_onBattleStartedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.as_onPrebattleInputStateLockedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isStateLocked)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.as_onVehicleSelectionConfirmedS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.as_updateVehicleStatusS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.moveSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, delta)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.notifyCursorDragging

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDragging)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.notifyCursorOver3dScene

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isOver3dScene)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.showHelp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7MarkersManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7MarkersManager._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7MarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7StartTimerSoundPlayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "setCountdown"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7StartTimerSoundPlayer.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7StartTimerSoundPlayer"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_ComponentsConfig__doAdd", 
    "getConfig", 
    "getViewsConfig", 
    "overrideViews"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig._ComponentsConfig__doAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig.getConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig.getViewsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig.overrideViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, override)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.DynamicAliases

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "DRONE_MUSIC_PLAYER", 
    "FINISH_SOUND_PLAYER", 
    "PREBATTLE_TIMER_SOUND_PLAYER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.EXTENDED_CLASSIC_CONFIG

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ComponentsConfig__config", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_ComponentsConfig__viewsConfig", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.GameEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 52, 
  "attribute_names": [
    "ARENA_BORDER_TYPE_CHANGED", 
    "BATTLE_LOADING", 
    "CALLOUT_DISPLAY_EVENT", 
    "CHANGE_AMMUNITION_SETUP", 
    "CHANGE_APP_RESOLUTION", 
    "CHARGE_RELEASED", 
    "CHOICE_CONSUMABLE", 
    "COMMANDER_HINT", 
    "CONTROL_MODE_CHANGE", 
    "CROSSHAIR_VIEW", 
    "CROSSHAIR_VISIBILITY", 
    "DESTROY_TIMERS_PANEL", 
    "EVENT_STATS", 
    "FADE_OUT_AND_IN", 
    "FULL_STATS", 
    "FULL_STATS_PERSONAL_RESERVES", 
    "FULL_STATS_QUEST_PROGRESS", 
    "GO_TO_PREBATTLE_HIGHLIGHTS", 
    "GUI_VISIBILITY", 
    "GUN_MARKER_VISIBILITY", 
    "HIDE_BTN_HINT", 
    "HIDE_CURSOR", 
    "HIDE_EXTERNAL_COMPONENTS", 
    "HIDE_LOBBY_SUB_CONTAINER_ITEMS", 
    "HIDE_VEHICLE_UPGRADE", 
    "MARKERS_2D_VISIBILITY", 
    "MINIMAP_CMD", 
    "MINIMAP_VISIBLE_CMD", 
    "NEXT_PLAYERS_PANEL_MODE", 
    "ON_BACKGROUND_ALPHA_CHANGE", 
    "ON_TARGET_VEHICLE_CHANGED", 
    "PLAYING_TIME_ON_ARENA", 
    "POINT_OF_INTEREST_ADDED", 
    "POINT_OF_INTEREST_REMOVED", 
    "PREBATTLE_INPUT_STATE_LOCKED", 
    "PRE_CHARGE", 
    "RADIAL_MENU_CMD", 
    "RESPOND_TO_CALLOUT", 
    "RETURN_FROM_PREBATTLE_HIGHLIGHTS", 
    "REVEAL_LOBBY_SUB_CONTAINER_ITEMS", 
    "ROLE_HINT_TOGGLE", 
    "SCREEN_SHOT_MADE", 
    "SHOW_BTN_HINT", 
    "SHOW_CURSOR", 
    "SHOW_EXTENDED_INFO", 
    "SHOW_EXTERNAL_COMPONENTS", 
    "SNIPER_CAMERA_TRANSITION", 
    "TOGGLE_DEBUG_PIERCING_PANEL", 
    "TOGGLE_GUI", 
    "TOGGLE_VOIP_CHANNEL_ENABLED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "addArenaCtrl", 
    "addHitDirection", 
    "addViewComponent", 
    "arenaVisitor", 
    "battleCache", 
    "dynamic", 
    "exit", 
    "getArenaDP", 
    "getCtx", 
    "getExitResult", 
    "handleContexChatCommand", 
    "handleShortcutChatCommand", 
    "invalidateVehicleState", 
    "invitations", 
    "isReplayPlaying", 
    "movingToRespawnBase", 
    "onBattleSessionStart", 
    "onBattleSessionStop", 
    "onUpdateObservedVehicleData", 
    "registerViewComponents", 
    "registerViewComponentsCtrl", 
    "removeArenaCtrl", 
    "removeViewComponent", 
    "repairPointAction", 
    "sendRequest", 
    "setPlayerVehicle", 
    "setVehicleHealth", 
    "shared", 
    "start", 
    "startVehicleVisual", 
    "stop", 
    "stopVehicleVisual", 
    "switchToPostmortem", 
    "switchVehicle", 
    "updateAvatarPrivateStats", 
    "updateObservedVehicleData", 
    "updateVehicleEffects", 
    "updateVehicleQuickShellChanger"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.addArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.addHitDirection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hitDirYaw, attackerID, damage, isBlocked, critFlags, isHighExplosive, damagedID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.addViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID, component, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.arenaVisitor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.battleCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.dynamic

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.exit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.getArenaDP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.getExitResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.handleContexChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.handleShortcutChatCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.invalidateVehicleState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.invitations

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.isReplayPlaying

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.movingToRespawnBase

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.registerViewComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.registerViewComponentsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.removeArenaCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controller)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

**Additional Topics:** Battle Logic

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.removeViewComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, componentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.repairPointAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, repairPointIndex, action, nextActionTime)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.sendRequest

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.setPlayerVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, vDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.setVehicleHealth

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isPlayerVehicle, vehicleID, newHealth, attackerID, attackReasonID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.shared

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, setup)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.startVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.stopVehicleVisual

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, isPlayerVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.switchToPostmortem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.switchVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.updateAvatarPrivateStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stats)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.updateObservedVehicleData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vID, extraData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.updateVehicleEffects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.updateVehicleQuickShellChanger

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isActive)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.KillCamMarkersManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_setupPlugins"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.KillCamMarkersManager._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.KillCamMarkersManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.LobbyNotifier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_LobbyNotifier__doNotify", 
    "setCountdown"
  ], 
  "bases": [
    "gui.battle_control.controllers.period_ctrl.IAbstractPeriodView"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.LobbyNotifier._LobbyNotifier__doNotify

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.LobbyNotifier"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.LobbyNotifier.setCountdown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, timeLeft)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page.LobbyNotifier"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._COMMON_CONFIG

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ComponentsConfig__config", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_ComponentsConfig__viewsConfig", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._COMP7_CONFIG

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ComponentsConfig__config", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_ComponentsConfig__viewsConfig", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "comp7_core.gui.Scaleform.daapi.view.battle.page._Comp7Config"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._Comp7Config

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_ComponentsVisibilityManager__POINotificationsPredicate", 
    "_ComponentsVisibilityManager__afterPrebattle", 
    "_ComponentsVisibilityManager__bansProgressWidgetPredicate", 
    "_ComponentsVisibilityManager__bansWidgetPredicate", 
    "_ComponentsVisibilityManager__carouselPredicate", 
    "_ComponentsVisibilityManager__changeState", 
    "_ComponentsVisibilityManager__controllingOwnVehicle", 
    "_ComponentsVisibilityManager__damageLogPredicate", 
    "_ComponentsVisibilityManager__damagePanelPredicate", 
    "_ComponentsVisibilityManager__decorativeCrosshairPanelPredicate", 
    "_ComponentsVisibilityManager__fragCorrelationBarPredicate", 
    "_ComponentsVisibilityManager__perksPanelPredicate", 
    "_ComponentsVisibilityManager__prebattleAmmoPredicate", 
    "_ComponentsVisibilityManager__ribbonPanelPredicate", 
    "_ComponentsVisibilityManager__setNeedUpdateState", 
    "_ComponentsVisibilityManager__updateState", 
    "_ComponentsVisibilityManager__vehicleMessagesPredicate", 
    "_ComponentsVisibilityManager__widgetsPanelPredicate", 
    "clear", 
    "getHidden", 
    "getVisible", 
    "setBattleLoaded", 
    "setFullStatsShown", 
    "updateControllingVehicle", 
    "updatePeriod", 
    "updateSelectionConfirmed"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__POINotificationsPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__afterPrebattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__bansProgressWidgetPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__bansWidgetPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__carouselPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__changeState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__controllingOwnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__damageLogPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__damagePanelPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__decorativeCrosshairPanelPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__fragCorrelationBarPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__perksPanelPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__prebattleAmmoPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__ribbonPanelPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__setNeedUpdateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__vehicleMessagesPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__widgetsPanelPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.getHidden

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.getVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.setBattleLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLoaded)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.setFullStatsShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isShown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.updateControllingVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, controllingVehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.updatePeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, period)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.updateSelectionConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._DynamicAliases

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "LOBBY_NOTIFIER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._EXTENDED_CONFIG

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ComponentsConfig__config", 
      "type": "__builtin__.tuple"
    }, 
    {
      "name": "_ComponentsConfig__viewsConfig", 
      "type": "__builtin__.tuple"
    }
  ], 
  "class": "gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._FULL_STATS_ALIAS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

fullStats

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page._SOUND_NAME

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp_7_bans_fly_backward

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.getRoleMessage

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.int2roman

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### comp7_core.gui.Scaleform.daapi.view.battle.page.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7_core.gui.Scaleform.daapi.view.battle.page.GameEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Instance found in module global namespace)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.page.ClassicPage (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.showHelp (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.as_onVehicleSelectionConfirmedS (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.notifyCursorOver3dScene (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.as_onPrebattleInputStateLockedS (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.as_onBattleStartedS (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.notifyCursorDragging (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.moveSpace (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePageMeta.as_updateVehicleStatusS (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Instance found in module global namespace)
- comp7_core.gui.Scaleform.daapi.view.battle.page - **IMPORTS** -> BattleReplay (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.page - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Instance found in module global namespace)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CTRL_MODE_NAME - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.DynamicAliases - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer.delayCallback (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer.destroy (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.CallbackDelayer.stopCallback (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page - **IMPORTS** -> gui.battle_control.event_dispatcher (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.page.BATTLE_CTRL_ID - **INHERITS** -> gui.battle_control.battle_constants.BATTLE_CTRL_ID (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.BATTLE_CTRL_ID - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.updatePeriod (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.updateSelectionConfirmed (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__vehicleMessagesPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__afterPrebattle (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.getVisible (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__updateState (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__ribbonPanelPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.getHidden (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__POINotificationsPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__perksPanelPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__damagePanelPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__widgetsPanelPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__carouselPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__controllingOwnVehicle (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__decorativeCrosshairPanelPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.clear (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__setNeedUpdateState (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.updateControllingVehicle (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__bansWidgetPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__prebattleAmmoPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__bansProgressWidgetPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.setFullStatsShown (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__damageLogPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__changeState (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager.setBattleLoaded (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page._ComponentsVisibilityManager._ComponentsVisibilityManager__fragCorrelationBarPredicate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.KillCamMarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.KillCamMarkersManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.KillCamMarkersManager._setupPlugins (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7StartTimerSoundPlayer - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.start_countdown_sound_player.StartCountdownSoundPlayer (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7StartTimerSoundPlayer - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7StartTimerSoundPlayer.setCountdown (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page - **IMPORTS** -> gui.battle_control.avatar_getter (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.page.LobbyNotifier - **INHERITS** -> gui.battle_control.controllers.period_ctrl.IAbstractPeriodView (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.LobbyNotifier - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.LobbyNotifier._LobbyNotifier__doNotify (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.LobbyNotifier - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.LobbyNotifier.setCountdown (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.BATTLE_VIEW_ALIASES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.getKeyByValue (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER._CONST_CONTAINER__doInit (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.getIterator (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.hasValue (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.ALL (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.CONST_CONTAINER.hasKey (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.page - **EXPOSES_RUNTIME_INSTANCE** -> gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Instance found in module global namespace)
- comp7_core.gui.Scaleform.daapi.view.battle.page - **EXPOSES_RUNTIME_INSTANCE** -> comp7_core.gui.Scaleform.daapi.view.battle.page._Comp7Config (Instance found in module global namespace)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7MarkersManager - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.markers2d.manager.MarkersManager (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7MarkersManager - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7MarkersManager._setupPlugins (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._Comp7Config - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.page.ComponentsConfig (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.page.IComponentsConfig (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig.getConfig (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig._ComponentsConfig__doAdd (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig.getViewsConfig (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.ComponentsConfig.overrideViews (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.repairPointAction (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.setPlayerVehicle (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.addViewComponent (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.updateAvatarPrivateStats (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.dynamic (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.removeArenaCtrl (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.getArenaDP (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.battleCache (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.movingToRespawnBase (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.sendRequest (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.handleContexChatCommand (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.updateVehicleEffects (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.updateObservedVehicleData (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.isReplayPlaying (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.start (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.exit (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.registerViewComponents (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.arenaVisitor (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.invalidateVehicleState (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.removeViewComponent (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.switchVehicle (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.startVehicleVisual (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.stop (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.addArenaCtrl (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.setVehicleHealth (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.shared (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.registerViewComponentsCtrl (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.getExitResult (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.switchToPostmortem (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.stopVehicleVisual (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_PROPERTY** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.invitations (Runtime property descriptor)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.handleShortcutChatCommand (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.addHitDirection (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.getCtx (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.IBattleSessionProvider.updateVehicleQuickShellChanger (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **INHERITS** -> comp7_core.gui.Scaleform.daapi.view.meta.Comp7BattlePageMeta.Comp7BattlePageMeta (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__onSelectionConfirmed (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage.notifyCursorOver3dScene (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._onBattleLoadingFinish (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__onVehicleChange (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage.showHelp (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__updateComponentsVisibility (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__updateCurrVehicleInfo (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage.moveSpace (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._onAvatarCtrlModeChanged (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__processCallout (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._stopBattleSession (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._switchToPostmortem (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__returnCamera (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__onArenaPeriodChange (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__refreshReturnCallback (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._dispose (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__onBattleStarted (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__setSelectionConfimed (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._startBattleSession (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._populate (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__onVehicleControlling (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__onPrebattleInputStateLocked (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._Comp7BattlePage__handleCalloutDisplayEvent (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage.notifyCursorDragging (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage - **DECLARES_METHOD** -> comp7_core.gui.Scaleform.daapi.view.battle.page.Comp7BattlePage._toggleFullStats (Runtime class dictionary)
- comp7_core.gui.Scaleform.daapi.view.battle.page._DynamicAliases - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_core.gui.Scaleform.daapi.view.battle.page - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- comp7_core.gui.Scaleform.daapi.view.battle.page - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.crosshair (Runtime module namespace reference)